<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1.0">
  <title>Tic-Tac-Toe Game</title>
  <style>
    :root {
      --primary: #2d8cff;
      --secondary: #f0f4fa;
      --accent: #1c253c;
      --win: #43d97b;
      --draw: #f4be38;
      --cell-size: min(22vw, 80px);
      print ('לצורך בדיקה')
    }
    body {
      background: var(--secondary);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      font-family: 'Segoe UI', 'Roboto', Arial, sans-serif;
      margin: 0;
    }
    main {
      background: #fff;
      border-radius: 18px;
      box-shadow: 0 5px 30px 0 rgba(50,70,100,0.08);
      padding: 32px 24px 24px 24px;
      max-width: 95vw;
      display: flex;
      flex-direction: column;
      align-items: center;
      min-width: 300px;
    }
    h1 {
      text-align: center;
      font-size: 2rem;
      letter-spacing: 1px;
      color: var(--primary);
    }
    .status {
      margin: 12px 0 24px 0;
      font-size: 1.25rem;
      min-height: 2.5em;
      font-weight: 500;
      color: var(--accent);
      text-align: center;
    }
    .board {
      display: grid;
      grid-template-columns: repeat(3, var(--cell-size));
      grid-template-rows: repeat(3, var(--cell-size));
      gap: 12px;
      justify-content: center;
      align-items: center;
    }
    .cell {
      width: var(--cell-size);
      height: var(--cell-size);
      background: var(--secondary);
      border-radius: 12px;
      box-shadow: 0 2px 8px rgba(44,85,125,0.10);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 2.3rem;
      font-weight: 600;
      color: var(--accent);
      cursor: pointer;
      transition: background 0.15s, color 0.15s, box-shadow 0.18s;
      user-select: none;
      outline: none;
      position: relative;
    }
    .cell[disabled] {
      color: #bbb;
      pointer-events: none;
      background: #f7f8fa;
      cursor: default;
    }
    .cell.win {
      background: var(--win) !important;
      color: #fff !important;
      animation: winner-glow 0.8s alternate infinite;
    }
    @keyframes winner-glow {
      from { box-shadow: 0 0 0 rgba(67,217,123,0); }
      to   { box-shadow: 0 0 16px 8px rgba(67,217,123,0.38); }
    }
    .cell:hover:not([disabled]):not(.win) {
      background: #e8f0ff;
      color: var(--primary);
    }
    .restart-btn {
      margin-top: 28px;
      padding: 12px 28px;
      font-size: 1.10rem;
      font-weight: 600;
      background: var(--primary);
      color: #fff;
      border: none;
      border-radius: 8px;
      box-shadow: 0 2px 10px 0 rgba(45,140,255,0.09);
      cursor: pointer;
      transition: background 0.21s;
      letter-spacing: 1px;
      outline: none;
    }
    .restart-btn:hover, .restart-btn:focus {
      background: #1061bb;
    }
    @media (max-width: 520px) {
      :root {
        --cell-size: 22vw;
      }
      main {
        padding: 14px 3vw 18px 3vw;
        min-width: unset;
      }
    }
    @media (max-width: 370px) {
      .status { font-size: 1rem; }
    }
  </style>
</head>
<body>
<main>
  <h1>Tic-Tac-Toe</h1>
  <div class="status" id="status">Loading...</div>
  <div class="board" id="board"></div>
  <button class="restart-btn" id="restartBtn">Restart / Play Again</button>
</main>
<script>
  // Game state
  let board = Array(9).fill('');
  let xIsNext = true; // true = X, false = O
  let gameActive = true;

  const WIN_COMBINATIONS = [
    [0,1,2], [3,4,5], [6,7,8], // rows
    [0,3,6], [1,4,7], [2,5,8], // cols
    [0,4,8], [2,4,6]           // diagonals
  ];

  // Cached DOM elements
  const boardEl = document.getElementById('board');
  const statusEl = document.getElementById('status');
  const restartBtn = document.getElementById('restartBtn');

  // Initialize UI and game
  function initGame() {
    board = Array(9).fill('');
    xIsNext = true;
    gameActive = true;
    renderBoard();
    updateStatus();
  }

  // Render the 3x3 grid and cell values
  function renderBoard() {
    boardEl.innerHTML = '';
    board.forEach((cell, idx) => {
      const cellBtn = document.createElement('button');
      cellBtn.className = 'cell';
      cellBtn.textContent = cell;
      cellBtn.tabIndex = 0;
      cellBtn.disabled = !!cell || !gameActive;
      cellBtn.setAttribute('data-idx', idx);
      cellBtn.setAttribute('aria-label', `Cell ${idx % 3 + 1}, Row ${Math.floor(idx/3) + 1}`);
      cellBtn.addEventListener('click', handleCellClick);
      boardEl.appendChild(cellBtn);
    });
  }

  // Handle cell click event
  function handleCellClick(e) {
    const idx = parseInt(e.target.getAttribute('data-idx'));
    if (!gameActive || board[idx]) return;

    board[idx] = xIsNext ? 'X' : 'O';
    renderBoard();

    const winnerInfo = checkWinner();
    if (winnerInfo) {
      gameActive = false;
      showWinner(winnerInfo);
    } else if (board.every(cell => cell)) {
      // Draw
      gameActive = false;
      statusEl.textContent = `It's a draw!`;
      statusEl.style.color = "var(--draw)";
    } else {
      xIsNext = !xIsNext;
      updateStatus();
    }
  }

  // Highlight winning cells and show message
  function showWinner({winner, line}) {
    // Highlight the winning line
    const cells = boardEl.querySelectorAll('.cell');
    line.forEach(i => cells[i].classList.add('win'));
    statusEl.textContent = `Player ${winner} wins! 🎉`;
    statusEl.style.color = "var(--win)";
    // Disable remaining cells
    cells.forEach(cell => cell.disabled = true);
  }

  // Update status message
  function updateStatus() {
    statusEl.textContent = `Player ${xIsNext ? 'X' : 'O'}'s turn`;
    statusEl.style.color = "var(--primary)";
  }

  // Check winner, return {winner,line} or null
  function checkWinner() {
    for (let combo of WIN_COMBINATIONS) {
      const [a,b,c] = combo;
      if (board[a] && board[a] === board[b] && board[a] === board[c]) {
        return {winner: board[a], line: combo};
      }
    }
    return null;
  }

  // Restart button handler
  restartBtn.addEventListener('click', initGame);

  // Start the game on initial load
  window.addEventListener('DOMContentLoaded', initGame);
</script>
</body>
</html>