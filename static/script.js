let screen = document.getElementById("screen");
let current = "";

function press(val) {
  current += val;
  screen.textContent = current;
}

function calculate() {
  try {
    let result = eval(current);
    screen.textContent = result;
    current = result.toString();
  } catch {
    screen.textContent = "Erreur";
    current = "";
  }
}

function reset() {
  current = "";
  screen.textContent = "0";
}
function press(val) {
  if (val === "%") {
    current = (parseFloat(current) / 100).toString();
    screen.textContent = current;
  } else {
    current += val;
    screen.textContent = current;
  }
}
function supp() {
  current = current.slice(0, -1);
  screen.textContent = current || "0";
}
