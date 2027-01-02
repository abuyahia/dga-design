/* Checks the attached file in the browser. The limits and the messages stand on .file-upload in the page;
   the server must check the file again. */
(() => {
  const root = document.querySelector('.contact-us-form .file-upload');
  if (!root) return;
  const input = root.querySelector('input[type=file]');
  const {maxBytes, errorSize, errorType, errorEmpty} = root.dataset;
  const types = input.accept.toLowerCase().split(',');
  const upload = PlatformFileUpload.mount(root, {
    validate(file) {
      if (!types.some(type => file.name.toLowerCase().endsWith(type))) return errorType;
      if (!file.size) return errorEmpty;
      return file.size > Number(maxBytes) ? errorSize : '';
    },
  });
  input.form.addEventListener('submit', event => {
    if (!upload.error) return;
    event.preventDefault();
    root.querySelector('[data-file-browse]').focus();
  });
})();
