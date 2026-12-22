const canvas = document.querySelector("#canvas");
const file = document.querySelector("#file");
const feedback = document.querySelector("#feedback");
const save = document.querySelector("#save");
let selectionRange;

document.addEventListener("selectionchange", () => {
  const selection = window.getSelection();
  if (selection.rangeCount && canvas.contains(selection.getRangeAt(0).commonAncestorContainer)) {
    selectionRange = selection.getRangeAt(0).cloneRange();
  }
});

function insert(command, value) {
  canvas.focus();
  const selection = window.getSelection();
  if (selectionRange && canvas.contains(selectionRange.commonAncestorContainer)) {
    selection.removeAllRanges();
    selection.addRange(selectionRange);
  }
  document.execCommand("styleWithCSS", false, false);
  document.execCommand(command, false, value);
  if (selection.rangeCount) selectionRange = selection.getRangeAt(0).cloneRange();
}

document.querySelector("#bold").onclick = () => insert("bold");
document.querySelector("#size").onchange = event => insert("fontSize", event.target.value);
document.querySelector("#picture").onclick = () => file.click();
canvas.addEventListener("paste", event => {
  event.preventDefault();
  insert("insertText", event.clipboardData.getData("text/plain"));
});
canvas.addEventListener("drop", event => event.preventDefault());

file.onchange = async () => {
  const image = file.files[0];
  if (!image) return;
  save.disabled = true;
  feedback.textContent = "正在处理图片…";
  try {
    if (image.size > 12 * 1024 * 1024) throw Error("请选择小于 12 MB 的图片。");
    const bitmap = await createImageBitmap(image);
    const scale = Math.min(1, 1200 / Math.max(bitmap.width, bitmap.height));
    const buffer = document.createElement("canvas");
    buffer.width = Math.max(1, Math.round(bitmap.width * scale));
    buffer.height = Math.max(1, Math.round(bitmap.height * scale));
    const ctx = buffer.getContext("2d");
    ctx.fillStyle = "white";
    ctx.fillRect(0, 0, buffer.width, buffer.height);
    ctx.drawImage(bitmap, 0, 0, buffer.width, buffer.height);
    bitmap.close();
    const url = buffer.toDataURL("image/jpeg", 0.78);
    if (canvas.innerHTML.length + url.length > 1500000) throw Error("本篇图片容量已满，请减少图片。");
    insert("insertImage", url);
    feedback.textContent = "";
  } catch (error) {
    feedback.textContent = error.name === "Error" ? error.message : "无法读取图片，请选择 JPG、PNG 或 WebP 文件。";
  } finally {
    file.value = "";
    save.disabled = false;
  }
};

document.querySelector("#composer").onsubmit = event => {
  const html = canvas.innerHTML;
  if ((!canvas.textContent.trim() && !canvas.querySelector("img")) ||
      new URLSearchParams({text: html}).toString().length > 2200000) {
    event.preventDefault();
    feedback.textContent = canvas.textContent.trim() || canvas.querySelector("img")
      ? "文章过大，请减少文字或图片。" : "请输入正文或插入图片。";
    canvas.focus();
    return;
  }
  document.querySelector("#payload").value = html;
};
