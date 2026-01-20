const statusElement = document.getElementById('status');
const resetBtn = document.getElementById('resetBtn');
const cells = document.querySelectorAll('.cell');

let isProcessing = false;

// Initialize
fetchState();

resetBtn.addEventListener('click', resetGame);

cells.forEach(cell => {
    cell.addEventListener('click', () => handleMove(parseInt(cell.dataset.index)));
});

async function fetchState() {
    try {
        const response = await fetch('/api/state');
        const data = await response.json();
        render(data);
    } catch (e) {
        statusElement.textContent = "Error connecting to server";
    }
}

async function handleMove(index) {
    if (isProcessing) return;

    isProcessing = true;
    try {
        const response = await fetch('/api/move', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ index })
        });

        if (response.ok) {
            const data = await response.json();
            render(data);
        } else {
            console.error('Invalid move');
        }
    } catch (e) {
        console.error(e);
    }
    isProcessing = false;
}

async function resetGame() {
    try {
        const response = await fetch('/api/reset', { method: 'POST' });
        const data = await response.json();
        render(data);
    } catch (e) {
        console.error(e);
    }
}

function render(data) {
    const board = data.board;
    cells.forEach((cell, i) => {
        cell.className = 'cell'; // Reset classes
        cell.textContent = ''; // Reset text
        if (board[i]) {
            cell.classList.add('taken', board[i].toLowerCase());
            cell.textContent = board[i];
        }
    });

    if (data.game_over) {
        if (data.winner === 'Draw') {
            statusElement.textContent = "It's a Draw!";
        } else {
            statusElement.textContent = `Player ${data.winner} Wins!`;
            if (data.winning_line) {
                data.winning_line.forEach(i => cells[i].classList.add('win'));
            }
        }
    } else {
        statusElement.textContent = `Player ${data.current_turn}'s Turn`;
    }
}
