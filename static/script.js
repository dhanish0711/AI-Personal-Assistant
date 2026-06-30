document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const liveTime = document.getElementById('live-time');
    const liveDate = document.getElementById('live-date');
    const chatHistory = document.getElementById('chat-history');
    const commandInput = document.getElementById('command-text-input');
    const sendBtn = document.getElementById('send-command-btn');
    const voiceBtn = document.getElementById('voice-trigger-btn');
    const listeningIndicator = document.getElementById('listening-indicator');
    
    // System Stats Elements
    const cpuVal = document.getElementById('cpu-val');
    const cpuProgress = document.getElementById('cpu-progress');
    const ramVal = document.getElementById('ram-val');
    const ramProgress = document.getElementById('ram-progress');
    const ramDetails = document.getElementById('ram-details');
    const diskVal = document.getElementById('disk-val');
    const diskProgress = document.getElementById('disk-progress');
    const diskDetails = document.getElementById('disk-details');

    // Quick Actions
    const quickActions = document.querySelectorAll('.action-btn');

    // Browser Speech Synthesis Setup (TTS)
    const ttsEnabled = true; // Use Web Speech API for voice response
    let ttsVoice = null;

    // Load browser speech synthesis voices
    function initTTS() {
        if ('speechSynthesis' in window) {
            const loadVoices = () => {
                const voices = window.speechSynthesis.getVoices();
                if (voices.length > 0) {
                    ttsVoice = voices.find(voice => 
                        voice.lang.startsWith('en') && 
                        (voice.name.includes('Google') || voice.name.includes('Natural') || voice.name.includes('Zira') || voice.name.includes('David'))
                    ) || voices.find(voice => voice.lang.startsWith('en')) || voices[0];
                }
            };
            loadVoices();
            if (window.speechSynthesis.onvoiceschanged !== undefined) {
                window.speechSynthesis.onvoiceschanged = loadVoices;
            }
        }
    }
    initTTS();

    function speakText(text) {
        if (!ttsEnabled || !('speechSynthesis' in window)) return;
        
        // Stop current speaking
        window.speechSynthesis.cancel();
        
        const cleanText = text.replace(/•/g, '').replace(/[\n\t]/g, ' '); // Clean list symbols
        const utterance = new SpeechSynthesisUtterance(cleanText);
        if (ttsVoice) {
            utterance.voice = ttsVoice;
        }
        utterance.rate = 1.0;
        utterance.pitch = 1.0;
        window.speechSynthesis.speak(utterance);
    }

    // 1. Live Date & Time clock updater
    function updateClock() {
        const now = new Date();
        
        // Format Time
        let hours = now.getHours();
        let minutes = now.getMinutes();
        let seconds = now.getSeconds();
        const ampm = hours >= 12 ? 'PM' : 'AM';
        hours = hours % 12;
        hours = hours ? hours : 12; // 0 should be 12
        minutes = minutes < 10 ? '0' + minutes : minutes;
        seconds = seconds < 10 ? '0' + seconds : seconds;
        liveTime.textContent = `${hours}:${minutes}:${seconds} ${ampm}`;
        
        // Format Date
        const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
        liveDate.textContent = now.toLocaleDateString('en-US', options);
    }
    setInterval(updateClock, 1000);
    updateClock();

    // 2. Poll System Stats every 2 seconds
    async function updateSystemStats() {
        try {
            const response = await fetch('/api/stats');
            if (response.ok) {
                const data = await response.json();
                
                // CPU Updates
                cpuVal.textContent = `${data.cpu}%`;
                cpuProgress.style.width = `${data.cpu}%`;
                
                // RAM Updates
                ramVal.textContent = `${data.memory}%`;
                ramProgress.style.width = `${data.memory}%`;
                ramDetails.textContent = `${data.memory_used_gb} GB / ${data.memory_total_gb} GB`;
                
                // Disk/Storage Updates
                diskVal.textContent = `${data.disk}%`;
                diskProgress.style.width = `${data.disk}%`;
                diskDetails.textContent = `${data.disk_free_gb} GB Free`;
            }
        } catch (error) {
            console.error("Error fetching system statistics:", error);
        }
    }
    setInterval(updateSystemStats, 2000);
    updateSystemStats(); // Initial check

    // 3. UI Helpers
    function appendChatBubble(sender, text) {
        const bubble = document.createElement('div');
        bubble.className = `chat-bubble ${sender}`;
        
        const avatar = document.createElement('div');
        avatar.className = 'bubble-avatar';
        avatar.innerHTML = sender === 'user' ? '<i class="fa-solid fa-user"></i>' : '<i class="fa-solid fa-robot"></i>';
        
        const content = document.createElement('div');
        content.className = 'bubble-content';
        
        const p = document.createElement('p');
        p.textContent = text;
        
        const time = document.createElement('span');
        time.className = 'bubble-time';
        const now = new Date();
        let hours = now.getHours() % 12 || 12;
        let minutes = now.getMinutes().toString().padStart(2, '0');
        time.textContent = `${hours}:${minutes} ${now.getHours() >= 12 ? 'PM' : 'AM'}`;
        
        content.appendChild(p);
        content.appendChild(time);
        bubble.appendChild(avatar);
        bubble.appendChild(content);
        
        chatHistory.appendChild(bubble);
        chatHistory.scrollTop = chatHistory.scrollHeight; // Scroll to bottom
    }

    // 4. API Request to execute commands
    async function submitCommand(commandText) {
        if (!commandText.trim()) return;
        
        // Append user bubble
        appendChatBubble('user', commandText);
        commandInput.value = ''; // clear input
        
        // Show indicator that Nova is thinking
        const thinkingBubble = document.createElement('div');
        thinkingBubble.className = 'chat-bubble assistant thinking';
        thinkingBubble.innerHTML = `
            <div class="bubble-avatar"><i class="fa-solid fa-robot"></i></div>
            <div class="bubble-content">
                <p><i class="fa-solid fa-ellipsis fa-bounce"></i> Thinking...</p>
            </div>
        `;
        chatHistory.appendChild(thinkingBubble);
        chatHistory.scrollTop = chatHistory.scrollHeight;

        try {
            const response = await fetch('/api/command', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ command: commandText })
            });

            // Remove thinking indicator
            thinkingBubble.remove();

            if (response.ok) {
                const data = await response.json();
                appendChatBubble('assistant', data.response);
                speakText(data.response);
            } else {
                const err = await response.json();
                appendChatBubble('assistant', `Error: ${err.detail || 'Could not process command.'}`);
            }
        } catch (error) {
            thinkingBubble.remove();
            appendChatBubble('assistant', `Failed to connect to assistant backend. Ensure server is running.`);
            console.error("Fetch error:", error);
        }
    }

    // 5. Trigger Web Speech Recognition (Browser STT)
    let recognition = null;
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = false;
        recognition.lang = 'en-US';

        recognition.onstart = () => {
            voiceBtn.classList.add('recording');
            listeningIndicator.style.display = 'inline-flex';
            window.speechSynthesis.cancel(); // Stop talking if listening
        };

        recognition.onend = () => {
            voiceBtn.classList.remove('recording');
            listeningIndicator.style.display = 'none';
        };

        recognition.onresult = (event) => {
            const speechToText = event.results[0][0].transcript;
            console.log("Speech recognized: " + speechToText);
            submitCommand(speechToText);
        };

        recognition.onerror = (event) => {
            console.error("Speech recognition error:", event.error);
            appendChatBubble('assistant', `Speech recognition error: ${event.error}. Feel free to type!`);
        };
    } else {
        voiceBtn.title = "Speech recognition not supported in this browser.";
        voiceBtn.style.opacity = '0.5';
    }

    // 6. Action Listeners
    sendBtn.addEventListener('click', () => {
        submitCommand(commandInput.value);
    });

    commandInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            submitCommand(commandInput.value);
        }
    });

    voiceBtn.addEventListener('click', () => {
        if (!recognition) {
            appendChatBubble('assistant', "Speech recognition is not supported in this browser. Please type your command.");
            return;
        }
        
        if (voiceBtn.classList.contains('recording')) {
            recognition.stop();
        } else {
            recognition.start();
        }
    });

    // Quick Action button listeners
    quickActions.forEach(btn => {
        btn.addEventListener('click', () => {
            const cmd = btn.getAttribute('data-cmd');
            submitCommand(cmd);
        });
    });
});
