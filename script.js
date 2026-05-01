const display = document.getElementById("display");
const statusEl = document.getElementById("status");

/**
 * Mirrors calculate.py behavior:
 * - build expression by appending characters
 * - '=' evaluates and writes result or 'Error'
 * - backspace deletes one char
 * - clear resets
 */

function setStatus(text, kind) {
  statusEl.textContent = text || "";
  statusEl.classList.remove("display__status--ok", "display__status--err");
  if (kind === "ok") statusEl.classList.add("display__status--ok");
  if (kind === "err") statusEl.classList.add("display__status--err");
}

function isErrorState() {
  return (display.value || "").trim() === "Error";
}

function appendValue(v) {
  if (isErrorState()) display.value = "";
  display.value += String(v);
  setStatus("");
  display.focus();
}

function clearAll() {
  display.value = "";
  setStatus("");
  display.focus();
}

function backspace() {
  if (isErrorState()) {
    display.value = "";
    setStatus("");
    return;
  }
  display.value = display.value.slice(0, -1);
  setStatus("");
  display.focus();
}

function isAllowedExpression(expr) {
  // Allow digits, operators, parentheses, dot and whitespace
  // (Keep it simple + safe; no letters, commas, or other JS tokens.)
  return /^[0-9+\-*/().\s]+$/.test(expr);
}

function evaluateExpression(exprRaw) {
  const expr = (exprRaw || "").trim();
  if (!expr) return { ok: true, value: "" };
  if (!isAllowedExpression(expr)) return { ok: false, error: "Geçersiz karakter" };

  try {
    // Safer than eval in that it doesn't have access to local scope,
    // but still requires strict input filtering above.
    // eslint-disable-next-line no-new-func
    const fn = new Function(`"use strict"; return (${expr});`);
    const result = fn();

    if (typeof result !== "number" || !Number.isFinite(result)) {
      return { ok: false, error: "Error" };
    }

    // Avoid -0
    const normalized = Object.is(result, -0) ? 0 : result;
    return { ok: true, value: String(normalized) };
  } catch {
    return { ok: false, error: "Error" };
  }
}

function equal() {
  const { ok, value, error } = evaluateExpression(display.value);
  if (ok) {
    display.value = value;
    if (value !== "") setStatus("OK", "ok");
  } else {
    display.value = "Error";
    setStatus(error === "Error" ? "Hatalı ifade" : error, "err");
  }
  display.focus();
  display.setSelectionRange(display.value.length, display.value.length);
}

document.addEventListener("click", (e) => {
  const btn = e.target.closest("button");
  if (!btn) return;

  const action = btn.dataset.action;
  const value = btn.dataset.value;

  if (action === "clear") return clearAll();
  if (action === "backspace") return backspace();
  if (action === "equal") return equal();
  if (typeof value === "string") return appendValue(value);
});

display.addEventListener("keydown", (e) => {
  const k = e.key;

  if (k === "Enter") {
    e.preventDefault();
    equal();
    return;
  }

  if (k === "Backspace") {
    // Let native backspace happen, but clear Error state first
    if (isErrorState()) {
      e.preventDefault();
      backspace();
    }
    return;
  }

  if (k === "Escape") {
    e.preventDefault();
    clearAll();
    return;
  }

  // If in Error state and user types allowed chars, replace
  if (isErrorState()) {
    const allowedKeys = "0123456789+-*/().";
    if (allowedKeys.includes(k)) {
      e.preventDefault();
      display.value = "";
      appendValue(k);
    }
  }
});

// Initial focus
display.focus();

