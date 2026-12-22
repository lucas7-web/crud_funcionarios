  const telInput = document.getElementById('telefone');
  const formcel = document.getElementById('employeeForm');

  // Máscara dinâmica (fixo ou celular)
  telInput.addEventListener('input', () => {
    let v = telInput.value.replace(/\D/g, ''); // só dígitos
    if (v.length > 11) v = v.slice(0, 11);

    if (v.length <= 10) {
      // formato fixo: (00) 1234-5678
      v = v.replace(/(\d{2})(\d)/, '($1) $2');
      v = v.replace(/(\d{4})(\d)/, '$1-$2');
    } else {
      // formato celular: (00) 91234-5678
      v = v.replace(/(\d{2})(\d)/, '($1) $2');
      v = v.replace(/(\d{5})(\d)/, '$1-$2');
    }

    telInput.value = v;
  });

  // Remove máscara antes de enviar
  formcel.addEventListener('submit', () => {
    telInput.value = telInput.value.replace(/\D/g, '');
  });