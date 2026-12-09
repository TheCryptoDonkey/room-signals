const statusPicker = document.querySelector('#status-select')
const signalPicker = document.querySelector('#signal-select')

function showSelection(picker, selector) {
  const option = picker.selectedOptions[0]
  for (const tag of document.querySelectorAll(selector)) {
    tag.hidden = !option.value
    if (tag.hidden) continue

    tag.querySelector('img').src = option.value
    tag.querySelector('span').textContent = option.textContent
  }
}

function updatePreview() {
  showSelection(statusPicker, '.current-status')
  showSelection(signalPicker, '.current-signal')
}

statusPicker.addEventListener('change', updatePreview)
signalPicker.addEventListener('change', updatePreview)
updatePreview()
