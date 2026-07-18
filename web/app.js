const state = {
  source: null,
  candidate: null,
};

const endpointInput = document.querySelector("#endpoint");
const score = document.querySelector("#score");
const scoreMeter = document.querySelector("#score-meter");
const verdict = document.querySelector("#verdict");

function setStatus(slot, label, tone = "") {
  const status = document.querySelector(`#${slot}-status`);
  status.className = `status ${tone}`.trim();
  status.textContent = label;
}

function renderResult(slot, rows) {
  const list = document.querySelector(`#${slot}-result`);
  list.innerHTML = "";

  for (const [label, value] of rows) {
    const term = document.createElement("dt");
    const detail = document.createElement("dd");
    term.textContent = label;
    detail.textContent = value;
    list.append(term, detail);
  }
}

function previewFile(slot, file) {
  const preview = document.querySelector(`#${slot}-preview`);
  const dropZone = preview.closest(".drop-zone");

  preview.src = URL.createObjectURL(file);
  dropZone.classList.add("has-image");
}

async function processFace(file) {
  const body = new FormData();
  body.append("image", file);

  const response = await fetch(endpointInput.value, {
    method: "POST",
    body,
  });

  if (!response.ok) {
    throw new Error(`Request failed with HTTP ${response.status}`);
  }

  return response.json();
}

function cosineSimilarity(left, right) {
  let dot = 0;
  let leftNorm = 0;
  let rightNorm = 0;

  for (let index = 0; index < left.length; index += 1) {
    dot += left[index] * right[index];
    leftNorm += left[index] * left[index];
    rightNorm += right[index] * right[index];
  }

  if (leftNorm === 0 || rightNorm === 0) {
    return 0;
  }

  return dot / (Math.sqrt(leftNorm) * Math.sqrt(rightNorm));
}

function updateScore() {
  if (!state.source?.embedding || !state.candidate?.embedding) {
    score.textContent = "--";
    scoreMeter.value = 0;
    verdict.textContent = "Upload two accepted face images to compare embeddings.";
    return;
  }

  const similarity = cosineSimilarity(state.source.embedding, state.candidate.embedding);
  const percentage = Math.max(0, Math.min(100, Math.round(similarity * 100)));

  score.textContent = `${percentage}%`;
  scoreMeter.value = percentage;

  if (percentage >= 80) {
    verdict.textContent = "Strong facial similarity based on the returned embeddings.";
  } else if (percentage >= 60) {
    verdict.textContent = "Moderate similarity. Try clearer, front-facing images.";
  } else {
    verdict.textContent = "Low similarity between these two embeddings.";
  }
}

async function handleUpload(slot, event) {
  const [file] = event.target.files;
  if (!file) {
    return;
  }

  state[slot] = null;
  previewFile(slot, file);
  setStatus(slot, "Processing", "busy");
  renderResult(slot, [["File", file.name]]);
  updateScore();

  try {
    const result = await processFace(file);

    if (!result.accepted) {
      const errorText = result.errors
        ?.map((error) => `${error.code}: ${error.message}`)
        .join(" ");

      setStatus(slot, "Rejected", "bad");
      renderResult(slot, [["Error", errorText || "Image was rejected."]]);
      return;
    }

    state[slot] = result;
    setStatus(slot, "Accepted", "good");
    renderResult(slot, [
      ["Quality", String(result.quality_score)],
      ["Dimensions", `${result.embedding_dimension}`],
      ["Version", result.embedding_version],
    ]);
  } catch (error) {
    setStatus(slot, "Failed", "bad");
    renderResult(slot, [["Error", error.message]]);
  } finally {
    updateScore();
  }
}

document
  .querySelector("#source-input")
  .addEventListener("change", (event) => handleUpload("source", event));

document
  .querySelector("#candidate-input")
  .addEventListener("change", (event) => handleUpload("candidate", event));
