

from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import date
from database import conectar

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensagem": "Backend do NassauTickets funcionando!",
        "status": "sucesso"
    })


@app.route("/api/status", methods=["GET"])
def verificar_status():
    conexao = conectar()

    if conexao is None:
        return jsonify({
            "status": "erro",
            "mensagem": "Não foi possível conectar ao banco."
        }), 500

    conexao.close()

    return jsonify({
        "status": "sucesso",
        "mensagem": "API e banco de dados conectados!"
    })


@app.route("/api/senhas", methods=["POST"])
def emitir_senha():

    dados = request.get_json(silent=True) or {}
    tipo = str(dados.get("tipo", "")).upper()

    if tipo not in ["SP", "SG", "SE"]:
        return jsonify({
            "erro": "Tipo inválido. Utilize SP, SG ou SE."
        }), 400

    conexao = conectar()

    if conexao is None:
        return jsonify({
            "erro": "Não foi possível conectar ao banco."
        }), 500

    cursor = conexao.cursor()

    try:
        hoje = date.today()

        # Iniciar transação para proteger a sequência
        conexao.start_transaction()

        # Criar o contador caso ainda não exista
        cursor.execute("""
            INSERT INTO contadores_senhas
            (data_referencia, tipo, sequencia)
            VALUES (%s, %s, 0)
            ON DUPLICATE KEY UPDATE sequencia = sequencia
        """, (hoje, tipo))

        # Bloquear o contador durante a geração da senha
        cursor.execute("""
            SELECT sequencia
            FROM contadores_senhas
            WHERE data_referencia = %s AND tipo = %s
            FOR UPDATE
        """, (hoje, tipo))

        sequencia_atual = cursor.fetchone()[0]
        nova_sequencia = sequencia_atual + 1

        # Atualizar a sequência
        cursor.execute("""
            UPDATE contadores_senhas
            SET sequencia = %s
            WHERE data_referencia = %s AND tipo = %s
        """, (nova_sequencia, hoje, tipo))

        # Gerar o número da senha
        numero = (
            hoje.strftime("%y%m%d")
            + "-"
            + tipo
            + f"{nova_sequencia:03d}"
        )

        # Registrar a senha no banco
        cursor.execute("""
            INSERT INTO senhas
            (numero, tipo, sequencia_dia, data_referencia, status)
            VALUES (%s, %s, %s, %s, 'AGUARDANDO')
        """, (numero, tipo, nova_sequencia, hoje))

        id_senha = cursor.lastrowid

        conexao.commit()

        return jsonify({
            "mensagem": "Senha emitida com sucesso!",
            "id": id_senha,
            "numero": numero,
            "tipo": tipo,
            "status": "AGUARDANDO"
        }), 201

    except Exception as erro:
        conexao.rollback()
        print("Erro ao emitir senha:", erro)

        return jsonify({
            "erro": "Não foi possível emitir a senha."
        }), 500

    finally:
        cursor.close()
        conexao.close()

@app.route("/api/atendimentos/iniciar", methods=["POST"])
def iniciar_atendimento():
    dados = request.get_json()
    numero = dados.get("numero")

    conexao = conectar()

    if conexao is None:
        return jsonify({"erro": "Erro de conexão com o banco"}), 500

    cursor = conexao.cursor()

    try:
        cursor.execute(
            "SELECT id, status FROM senhas WHERE numero = %s",
            (numero,)
        )
        senha = cursor.fetchone()

        if senha is None:
            return jsonify({"erro": "Senha não encontrada"}), 404

        if senha[1] != "CHAMADA":
            return jsonify({"erro": "A senha não está aguardando atendimento"}), 400

        cursor.execute(
            "UPDATE senhas SET status = 'EM_ATENDIMENTO' WHERE id = %s",
            (senha[0],)
        )

        cursor.execute(
            "UPDATE atendimentos SET inicio_atendimento = NOW() WHERE senha_id = %s",
            (senha[0],)
        )

        conexao.commit()

        return jsonify({
            "mensagem": "Atendimento iniciado com sucesso!",
            "status": "EM_ATENDIMENTO"
        })

    except Exception as erro:
        conexao.rollback()
        return jsonify({"erro": str(erro)}), 500

    finally:
        cursor.close()
        conexao.close()


@app.route("/api/atendimentos/finalizar", methods=["POST"])
def finalizar_atendimento():
    dados = request.get_json(silent=True) or {}
    numero = dados.get("numero")

    if not numero:
        return jsonify({"erro": "Informe o número da senha."}), 400

    conexao = conectar()
    if conexao is None:
        return jsonify({"erro": "Erro de conexão com o banco."}), 500

    cursor = conexao.cursor()

    try:
        conexao.start_transaction()

        cursor.execute("""
            SELECT id FROM senhas
            WHERE numero = %s AND status = 'EM_ATENDIMENTO'
            FOR UPDATE
        """, (numero,))

        senha = cursor.fetchone()

        if senha is None:
            conexao.rollback()
            return jsonify({"erro": "Senha não está em atendimento."}), 404

        cursor.execute("""
            UPDATE senhas
            SET status = 'ATENDIDA'
            WHERE id = %s
        """, (senha[0],))

        cursor.execute("""
            UPDATE atendimentos
            SET fim_atendimento = NOW()
            WHERE senha_id = %s
        """, (senha[0],))

        conexao.commit()

        return jsonify({
            "mensagem": "Atendimento finalizado!",
            "numero": numero,
            "status": "ATENDIDA"
        }), 200

    except Exception as erro:
        conexao.rollback()
        print("Erro ao finalizar atendimento:", erro)
        return jsonify({"erro": "Não foi possível finalizar o atendimento."}), 500

    finally:
        cursor.close()
        conexao.close()


@app.route("/api/atendimentos/rechamar", methods=["POST"])
def rechamar_senha():
    dados = request.get_json(silent=True) or {}
    numero = dados.get("numero")

    if not numero:
        return jsonify({"erro": "Informe o número da senha."}), 400

    conexao = conectar()
    if conexao is None:
        return jsonify({"erro": "Erro de conexão com o banco."}), 500

    cursor = conexao.cursor()

    try:
        conexao.start_transaction()

        cursor.execute("""
            SELECT id FROM senhas
            WHERE numero = %s AND status = 'CHAMADA'
            FOR UPDATE
        """, (numero,))

        senha = cursor.fetchone()

        if senha is None:
            conexao.rollback()
            return jsonify({"erro": "Senha não está aguardando a segunda chamada."}), 404

        cursor.execute("""
            UPDATE senhas
            SET status = 'CHAMADA_NOVAMENTE'
            WHERE id = %s
        """, (senha[0],))

        cursor.execute("""
            UPDATE atendimentos
            SET segunda_chamada = NOW()
            WHERE senha_id = %s
        """, (senha[0],))

        conexao.commit()

        return jsonify({
            "mensagem": "Segunda chamada registrada!",
            "numero": numero,
            "status": "CHAMADA_NOVAMENTE"
        }), 200

    except Exception as erro:
        conexao.rollback()
        print("Erro na segunda chamada:", erro)
        return jsonify({"erro": "Não foi possível registrar a segunda chamada."}), 500

    finally:
        cursor.close()
        conexao.close()


@app.route("/api/senhas/ultimas", methods=["GET"])
def ultimas_senhas():
    conexao = conectar()

    if conexao is None:
        return jsonify({"erro": "Erro de conexão com o banco."}), 500

    cursor = conexao.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                s.numero,
                s.tipo,
                a.guiche_id,
                a.primeira_chamada
            FROM atendimentos a
            INNER JOIN senhas s ON s.id = a.senha_id
            WHERE a.primeira_chamada IS NOT NULL
            ORDER BY a.primeira_chamada DESC
            LIMIT 5
        """)

        senhas = cursor.fetchall()

        return jsonify({"senhas": senhas}), 200

    except Exception as erro:
        print("Erro ao consultar últimas senhas:", erro)
        return jsonify({
            "erro": "Não foi possível consultar as últimas senhas."
        }), 500

    finally:
        cursor.close()
        conexao.close()


@app.route("/api/atendimentos/nao-compareceu", methods=["POST"])
def nao_compareceu():
    dados = request.get_json(silent=True) or {}
    numero = dados.get("numero")

    if not numero:
        return jsonify({"erro": "Informe o número da senha."}), 400

    conexao = conectar()
    if conexao is None:
        return jsonify({"erro": "Erro de conexão com o banco."}), 500

    cursor = conexao.cursor()

    try:
        conexao.start_transaction()

        cursor.execute("""
            SELECT id FROM senhas
            WHERE numero = %s AND status = 'CHAMADA_NOVAMENTE'
            FOR UPDATE
        """, (numero,))

        senha = cursor.fetchone()

        if senha is None:
            conexao.rollback()
            return jsonify({"erro": "Senha não está na segunda chamada."}), 404

        cursor.execute("""
            UPDATE senhas
            SET status = 'NAO_COMPARECEU'
            WHERE id = %s
        """, (senha[0],))

        conexao.commit()

        return jsonify({
            "mensagem": "Não comparecimento registrado!",
            "numero": numero,
            "status": "NAO_COMPARECEU"
        }), 200

    except Exception as erro:
        conexao.rollback()
        print("Erro ao registrar não comparecimento:", erro)
        return jsonify({"erro": "Não foi possível registrar o não comparecimento."}), 500

    finally:
        cursor.close()
        conexao.close()


@app.route("/api/senhas/proxima", methods=["POST"])
def chamar_proxima_senha():
    dados = request.get_json(silent=True) or {}
    usuario_id = dados.get("usuario_id")
    guiche_id = dados.get("guiche_id")

    if not usuario_id or not guiche_id:
        return jsonify({"erro": "Informe o usuário e o guichê."}), 400

    conexao = conectar()
    if conexao is None:
        return jsonify({"erro": "Erro de conexão com o banco."}), 500

    cursor = conexao.cursor()

    try:
        conexao.start_transaction()

        cursor.execute(
            "SELECT id FROM usuarios WHERE id = %s AND ativo = 1",
            (usuario_id,)
        )
        if cursor.fetchone() is None:
            conexao.rollback()
            return jsonify({"erro": "Atendente inválido."}), 404

        cursor.execute(
            "SELECT id FROM guiches WHERE id = %s AND ativo = 1",
            (guiche_id,)
        )
        if cursor.fetchone() is None:
            conexao.rollback()
            return jsonify({"erro": "Guichê inválido."}), 404

        cursor.execute("""
            SELECT ultimo_grupo FROM controle_fila
            WHERE id = 1 FOR UPDATE
        """)
        controle = cursor.fetchone()

        if controle is None:
            raise Exception("Controle da fila não encontrado.")

        ultimo_grupo = controle[0]
        hoje = date.today()

        if ultimo_grupo == "SECUNDARIA":
            preferido = "SP"
        else:
            preferido = "SECUNDARIA"

        if preferido == "SP":
            cursor.execute("""
                SELECT id, numero, tipo FROM senhas
                WHERE tipo = 'SP' AND status = 'AGUARDANDO'
                AND data_referencia = %s
                ORDER BY sequencia_dia LIMIT 1 FOR UPDATE
            """, (hoje,))
        else:
            cursor.execute("""
                SELECT id, numero, tipo FROM senhas
                WHERE tipo IN ('SE', 'SG') AND status = 'AGUARDANDO'
                AND data_referencia = %s
                ORDER BY CASE tipo WHEN 'SE' THEN 1 ELSE 2 END,
                sequencia_dia LIMIT 1 FOR UPDATE
            """, (hoje,))

        senha = cursor.fetchone()

        if senha is None:
            if preferido == "SP":
                cursor.execute("""
                    SELECT id, numero, tipo FROM senhas
                    WHERE tipo IN ('SE', 'SG') AND status = 'AGUARDANDO'
                    AND data_referencia = %s
                    ORDER BY CASE tipo WHEN 'SE' THEN 1 ELSE 2 END,
                    sequencia_dia LIMIT 1 FOR UPDATE
                """, (hoje,))
            else:
                cursor.execute("""
                    SELECT id, numero, tipo FROM senhas
                    WHERE tipo = 'SP' AND status = 'AGUARDANDO'
                    AND data_referencia = %s
                    ORDER BY sequencia_dia LIMIT 1 FOR UPDATE
                """, (hoje,))
            senha = cursor.fetchone()

        if senha is None:
            conexao.commit()
            return jsonify({"mensagem": "Não existem senhas aguardando."}), 404

        senha_id, numero, tipo = senha

        cursor.execute("""
            UPDATE senhas SET status = 'CHAMADA' WHERE id = %s
        """, (senha_id,))

        cursor.execute("""
            INSERT INTO atendimentos
            (senha_id, usuario_id, guiche_id, primeira_chamada)
            VALUES (%s, %s, %s, NOW())
        """, (senha_id, usuario_id, guiche_id))

        grupo = "SP" if tipo == "SP" else "SECUNDARIA"

        cursor.execute("""
            UPDATE controle_fila SET ultimo_grupo = %s WHERE id = 1
        """, (grupo,))

        conexao.commit()

        return jsonify({
            "mensagem": "Senha chamada com sucesso!",
            "numero": numero,
            "tipo": tipo,
            "status": "CHAMADA",
            "usuario_id": usuario_id,
            "guiche_id": guiche_id
        }), 200

    except Exception as erro:
        conexao.rollback()
        print("Erro ao chamar senha:", erro)
        return jsonify({"erro": "Não foi possível chamar a senha."}), 500

    finally:
        cursor.close()
        conexao.close()


if __name__ == "__main__":
    app.run(debug=True)
