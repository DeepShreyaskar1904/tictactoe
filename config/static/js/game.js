const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");
const restartBtn = document.getElementById("restart");

const friendBtn = document.getElementById("friend-mode");
const computerBtn = document.getElementById("computer-mode");
const themeBtn = document.getElementById("theme-toggle");

let currentPlayer = "X";
let gameRunning = true;
let gameMode = "friend";

let board = [
    "", "", "",
    "", "", "",
    "", "", ""
];

const winPatterns = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],

    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],

    [0, 4, 8],
    [2, 4, 6]
];

/* ==========================
   EVENT LISTENERS
========================== */

cells.forEach(cell => {
    cell.addEventListener("click", cellClicked);
});

restartBtn.addEventListener("click", restartGame);

friendBtn.addEventListener("click", () => {
    gameMode = "friend";
    restartGame();
    statusText.innerHTML = "Friend Mode Selected";
});

computerBtn.addEventListener("click", () => {
    gameMode = "computer";
    restartGame();
    statusText.innerHTML = "Computer Mode Selected";
});

themeBtn.addEventListener("click", toggleTheme);

/* ==========================
   CELL CLICK
========================== */

function cellClicked() {

    const index = this.getAttribute("data-index");

    if (board[index] !== "" || !gameRunning) {
        return;
    }

    board[index] = currentPlayer;
    this.innerHTML = currentPlayer;

    checkWinner();

    if (
        gameMode === "computer" &&
        gameRunning &&
        currentPlayer === "O"
    ) {
        setTimeout(computerMove, 500);
    }
}

/* ==========================
   CHANGE PLAYER
========================== */

function changePlayer() {

    currentPlayer =
        currentPlayer === "X"
            ? "O"
            : "X";

    if (gameMode === "computer") {

        if (currentPlayer === "X") {
            statusText.innerHTML = "Your Turn";
        } else {
            statusText.innerHTML = "Computer Turn";
        }

    } else {

        statusText.innerHTML =
            `Player ${currentPlayer} Turn`;

    }
}

/* ==========================
   CHECK WINNER
========================== */

function checkWinner() {

    let winner = false;

    for (let pattern of winPatterns) {

        let a = board[pattern[0]];
        let b = board[pattern[1]];
        let c = board[pattern[2]];

        if (a === "") {
            continue;
        }

        if (a === b && b === c) {
            winner = true;
            break;
        }
    }

    if (winner) {

        // COMPUTER MODE
        if (gameMode === "computer") {

            if (currentPlayer === "X") {

                statusText.innerHTML = "You Win!";
                saveGameResult("WIN");

            } else {

                statusText.innerHTML = "Computer Wins!";
                saveGameResult("LOSS");

            }

        }

        // FRIEND MODE
        else {

            statusText.innerHTML =
                `Player ${currentPlayer} Wins!`;

            // Login User = Player X
            if (currentPlayer === "X") {

                saveGameResult("WIN");

            } else {

                saveGameResult("LOSS");

            }
        }

        gameRunning = false;
        return;
    }

    // DRAW

    if (!board.includes("")) {

        statusText.innerHTML = "Game Draw!";

        saveGameResult("DRAW");

        gameRunning = false;
        return;
    }

    changePlayer();
}

/* ==========================
   COMPUTER MOVE
========================== */

function computerMove() {

    let emptyCells = [];

    board.forEach((value, index) => {

        if (value === "") {
            emptyCells.push(index);
        }

    });

    if (emptyCells.length === 0) {
        return;
    }

    let randomIndex =
        emptyCells[
        Math.floor(
            Math.random() * emptyCells.length
        )
        ];

    board[randomIndex] = "O";

    cells[randomIndex].innerHTML = "O";

    checkWinner();
}

/* ==========================
   RESTART GAME
========================== */

function restartGame() {

    board = [
        "", "", "",
        "", "", "",
        "", "", ""
    ];

    currentPlayer = "X";
    gameRunning = true;

    cells.forEach(cell => {
        cell.innerHTML = "";
    });

    statusText.innerHTML =
        gameMode === "computer"
            ? "Your Turn"
            : "Player X Turn";
}

/* ==========================
   SAVE GAME RESULT
========================== */

function saveGameResult(result) {

    const csrfToken =
        document.getElementById("csrf-token")?.value;

    if (!csrfToken) {
        console.error("CSRF Token Not Found");
        return;
    }

    let modeValue =
        gameMode === "computer"
            ? "COMPUTER"
            : "FRIEND";

    fetch("/save-game/", {

        method: "POST",

        headers: {

            "Content-Type": "application/json",

            "X-CSRFToken": csrfToken

        },

        body: JSON.stringify({

            mode: modeValue,

            result: result

        })

    })
        .then(response => response.json())
        .then(data => {

            console.log(
                "Game Saved Successfully",
                data
            );

        })
        .catch(error => {

            console.error(
                "Error Saving Game",
                error
            );

        });
}

/* ==========================
   THEME TOGGLE
========================== */

function toggleTheme() {

    document.body.classList.toggle(
        "light-theme"
    );

    if (
        document.body.classList.contains(
            "light-theme"
        )
    ) {

        localStorage.setItem(
            "theme",
            "light"
        );

    } else {

        localStorage.setItem(
            "theme",
            "dark"
        );

    }
}

/* ==========================
   LOAD SAVED THEME
========================== */

window.onload = function () {

    const theme =
        localStorage.getItem("theme");

    if (theme === "light") {

        document.body.classList.add(
            "light-theme"
        );
    }

    restartGame();
};