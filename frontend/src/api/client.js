const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

export async function predict(patient) {
  let response;
  try {
    response = await fetch(`${API_URL}/predict`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(patient),
    });
  } catch {
    throw new Error('Não foi possível conectar à API. Verifique se o back-end está rodando.');
  }

  const body = await response.json().catch(() => ({}));
  if (!response.ok) {
    const error = new Error(body.message || `Erro ${response.status} ao consultar a API.`);
    error.fieldErrors = body.errors;
    throw error;
  }
  return body;
}
