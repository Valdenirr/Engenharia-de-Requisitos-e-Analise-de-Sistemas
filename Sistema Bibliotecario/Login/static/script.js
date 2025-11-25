
function validarCPF(cpf) {
  cpf = cpf.replace(/\D/g, ''); 

  if (cpf.length !== 11 || /^(\d)\1{10}$/.test(cpf)) return false;

  let soma = 0, resto;

  // Validação do Primeiro Dígito Verificador
  for (let i = 1; i <= 9; i++) soma += parseInt(cpf.substring(i - 1, i)) * (11 - i);
  resto = (soma * 10) % 11;
  if (resto === 10 || resto === 11) resto = 0;
  if (resto !== parseInt(cpf.substring(9, 10))) return false;

  // Validação do Segundo Dígito Verificador
  soma = 0;
  for (let i = 1; i <= 10; i++) soma += parseInt(cpf.substring(i - 1, i)) * (12 - i);
  resto = (soma * 10) % 11;
  if (resto === 10 || resto === 11) resto = 0;
  if (resto !== parseInt(cpf.substring(10, 11))) return false;

  return true;
}

// MUDANÇA ESSENCIAL: CHAME A FUNÇÃO DENTRO DE UM CONSOLE.LOG
console.log("Teste de CPF Válido:", validarCPF("227.062.248-70")); 
console.log("Teste de CPF Repetido:", validarCPF("111.111.111-11"));