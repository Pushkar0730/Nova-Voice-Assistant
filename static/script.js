const micButton = document.getElementById('micButton');

function stopSpeaking() {
  if (window.speechSynthesis.speaking) {
    window.speechSynthesis.cancel();
  }
}

function speakResponse(text) {
  const synth = window.speechSynthesis;
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = 'en-IN';
  synth.speak(utter);
}

function typeResponse(text) {
  const status = document.getElementById('status');
  status.innerText = '';
  let i = 0;
  const typing = setInterval(() => {
    status.innerText += text.charAt(i);
    i++;
    if (i >= text.length) clearInterval(typing);
  }, 30);
}

function startListening() {
  stopSpeaking();
  micButton.classList.add('listening');

  const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  recognition.lang = 'en-IN';
  recognition.interimResults = false;
  recognition.maxAlternatives = 1;

  const status = document.getElementById('status');
  status.innerText = '🎤 Listening...';
  recognition.start();

  recognition.onresult = function(event) {
    micButton.classList.remove('listening');
    const voiceCommand = event.results[0][0].transcript;
    status.innerText = '🧠 Processing: ' + voiceCommand;

    fetch('/command', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ command: voiceCommand })
    })
    .then(response => response.json())
    .then(data => {
      typeResponse('🔊 Nova says: ' + data.response);
      speakResponse(data.response);
    })
    .catch(error => {
      status.innerText = 'Error: ' + error;
    });
  };

  recognition.onerror = function(event) {
    micButton.classList.remove('listening');
    status.innerText = 'Voice error: ' + event.error;
  };
}