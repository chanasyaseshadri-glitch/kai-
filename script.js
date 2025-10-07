let step = 0;
let userData = {};
let concerns = [];

const chatBox = document.getElementById('chat-box');
const inputArea = document.getElementById('input-area');

function addMessage(text, sender) {
    const msg = document.createElement('div');
    msg.className = `message ${sender}`;
    msg.textContent = text;
    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function clearInput() {
    inputArea.innerHTML = '';
}

function addInput(type, options = []) {
    clearInput();
    let input;
    if (type === 'text') {
        input = document.createElement('input');
        input.type = 'text';
    } else if (type === 'number') {
        input = document.createElement('input');
        input.type = 'number';
    } else if (type === 'select') {
        input = document.createElement('select');
        options.forEach(opt => {
            const option = document.createElement('option');
            option.value = opt;
            option.textContent = opt;
            input.appendChild(option);
        });
    } else if (type === 'multiselect') {
        input = document.createElement('select');
        input.multiple = true;
        concerns.forEach(opt => {
            const option = document.createElement('option');
            option.value = opt;
            option.textContent = opt;
            input.appendChild(option);
        });
    } else if (type === 'checkbox') {
        input = document.createElement('input');
        input.type = 'checkbox';
        input.id = 'analysis';
    }
    const button = document.createElement('button');
    button.textContent = 'Submit';
    button.onclick = () => handleSubmit(input, type);
    inputArea.appendChild(input);
    inputArea.appendChild(button);
}

function handleSubmit(input, type) {
    let value;
    if (type === 'multiselect') {
        value = Array.from(input.selectedOptions).map(opt => opt.value);
    } else if (type === 'checkbox') {
        value = input.checked;
    } else {
        value = input.value;
    }
    if (type === 'multiselect') {
        addMessage(value.join(', '), 'user');
    } else if (type === 'checkbox') {
        addMessage(value ? 'Yes' : 'No', 'user');
    } else {
        addMessage(value, 'user');
    }
    userData[Object.keys(userData)[step] || 'extra'] = value;
    step++;
    nextStep();
}

function nextStep() {
    if (step === 0) {
        addMessage("Hi! What's your name?", 'bot');
        addInput('text');
    } else if (step === 1) {
        userData.name = userData.extra;
        delete userData.extra;
        addMessage("What's your gender?", 'bot');
        addInput('select', ['Male', 'Female', 'Other']);
    } else if (step === 2) {
        userData.gender = userData.extra;
        delete userData.extra;
        addMessage("What's your age?", 'bot');
        addInput('number');
    } else if (step === 3) {
        userData.age = userData.extra;
        delete userData.extra;
        addMessage("Select your skin concerns (hold Ctrl to select multiple):", 'bot');
        addInput('multiselect');
    } else if (step === 4) {
        userData.problems = userData.extra;
        delete userData.extra;
        addMessage("How long have you had these conditions?", 'bot');
        addInput('text');
    } else if (step === 5) {
        userData.duration = userData.extra;
        delete userData.extra;
        addMessage("Are you on any medications? (If yes, list them)", 'bot');
        addInput('text');
    } else if (step === 6) {
        userData.medications = userData.extra;
        delete userData.extra;
        addMessage("Would you like skin analysis for better results?", 'bot');
        addInput('checkbox');
    } else if (step === 7) {
        userData.skin_analysis = userData.extra;
        delete userData.extra;
        // Submit
        fetch('/recommend', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(userData)
        })
        .then(res => res.json())
        .then(data => {
            addMessage(data.routine, 'bot');
            clearInput();
        });
    }
}

window.onload = () => {
    fetch('/concerns')
    .then(res => res.json())
    .then(data => {
        concerns = data;
        nextStep();
    });
};
