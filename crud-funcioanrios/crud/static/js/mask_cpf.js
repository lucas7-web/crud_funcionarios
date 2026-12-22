
  const cpfInput = document.getElementById('cpf');
  const form = document.getElementById('employeeForm');

  // Máscara de CPF
  cpfInput.addEventListener('input', () => {
    let v = cpfInput.value.replace(/\D/g, ''); // só números
    if (v.length > 11) v = v.slice(0, 11);

    // aplica a máscara
    v = v.replace(/(\d{3})(\d)/, '$1.$2');
    v = v.replace(/(\d{3})(\d)/, '$1.$2');
    v = v.replace(/(\d{3})(\d{1,2})$/, '$1-$2');

    cpfInput.value = v;
  });

  // Remove máscara antes de enviar
  form.addEventListener('submit', () => {
    cpfInput.value = cpfInput.value.replace(/\D/g, '');
  });
