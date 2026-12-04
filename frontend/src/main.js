import './style.css'

document.querySelector('#app').innerHTML = `
  <main class="container">
    <header>
      <h1>Remote View</h1>
      <p>Compartilhe sua tela diretamente pelo navegador.</p>
    </header>

    <section class="screen-container">
      <video id="screenPreview" autoplay playsinline></video>

      <p id="status">Nenhuma tela sendo compartilhada.</p>

      <div class="buttons">
        <button id="startButton">Compartilhar tela</button>
        <button id="stopButton" disabled>Encerrar compartilhamento</button>
      </div>
    </section>
  </main>
`

const screenPreview = document.querySelector('#screenPreview')
const status = document.querySelector('#status')
const startButton = document.querySelector('#startButton')
const stopButton = document.querySelector('#stopButton')

let screenStream = null

// Inicia o compartilhamento da tela
startButton.addEventListener('click', async () => {
  try {
    screenStream = await navigator.mediaDevices.getDisplayMedia({
      video: true,
      audio: false
    })

    screenPreview.srcObject = screenStream

    status.textContent = 'Tela sendo compartilhada.'
    startButton.disabled = true
    stopButton.disabled = false

    // Detecta quando o usuário encerra pelo navegador
    screenStream.getVideoTracks()[0].addEventListener('ended', stopSharing)

  } catch (error) {
    console.error('Erro ao compartilhar tela:', error)
    status.textContent = 'Não foi possível iniciar o compartilhamento.'
  }
})

// Encerra o compartilhamento
function stopSharing() {
  if (screenStream) {
    screenStream.getTracks().forEach(track => track.stop())
    screenStream = null
  }

  screenPreview.srcObject = null

  status.textContent = 'Nenhuma tela sendo compartilhada.'
  startButton.disabled = false
  stopButton.disabled = true
}

stopButton.addEventListener('click', stopSharing)
