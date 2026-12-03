
import { useState } from 'react'
import './App.css'

function App() {
  const [tipo, setTipo] = useState('SP')
  const [senhaEmitida, setSenhaEmitida] = useState('')
  const [senhaChamada, setSenhaChamada] = useState('')
  const [mensagem, setMensagem] = useState('Sistema pronto para atendimento.')

  async function enviar(url, dados) {
    try {
      const resposta = await fetch(`http://127.0.0.1:5000${url}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(dados)
      })

      const resultado = await resposta.json()

      if (!resposta.ok) {
        throw new Error(resultado.erro || resultado.mensagem)
      }

      setMensagem(resultado.mensagem)

      if (url === '/api/senhas' && resultado.numero) {
        setSenhaEmitida(resultado.numero)
      }

      if (url === '/api/senhas/proxima' && resultado.numero) {
        setSenhaChamada(resultado.numero)
      }

    } catch (erro) {
      setMensagem(erro.message)
    }
  }

  return (
    <main className="container">
      <h1>NassauTickets</h1>
      <p>Sistema de Controle de Atendimento</p>

      <section className="painel">
        <h2>Emitir senha</h2>

        <select value={tipo} onChange={e => setTipo(e.target.value)}>
          <option value="SP">Prioritária (SP)</option>
          <option value="SE">Entrega de exames (SE)</option>
          <option value="SG">Geral (SG)</option>
        </select>

        <button onClick={() => enviar('/api/senhas', { tipo })}>
          Emitir senha
        </button>

        <h3>Senha emitida: {senhaEmitida || 'Nenhuma'}</h3>
      </section>

      <section className="painel">
        <h2>Atendimento</h2>

        <button onClick={() => enviar('/api/senhas/proxima', {
          usuario_id: 1,
          guiche_id: 1
        })}>
          Chamar próxima senha
        </button>

        <h3>Senha chamada: {senhaChamada || 'Nenhuma'}</h3>

        <button disabled={!senhaChamada} onClick={() =>
          enviar('/api/atendimentos/iniciar', { numero: senhaChamada })
        }>
          Iniciar atendimento
        </button>

        <button disabled={!senhaChamada} onClick={() =>
          enviar('/api/atendimentos/finalizar', { numero: senhaChamada })
        }>
          Finalizar atendimento
        </button>
      </section>

      <div className="mensagem">{mensagem}</div>
    </main>
  )
}

export default App
