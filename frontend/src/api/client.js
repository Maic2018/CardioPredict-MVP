import { API_URL } from '../config';

/** Erro da API com os erros de validação por campo (quando houver). */
export class ApiError extends Error {
  constructor(message, fieldErrors = {}) {
    super(message);
    this.name = 'ApiError';
    this.fieldErrors = fieldErrors;
  }
}

export async function predict(patient) {
  let response;
  try {
    response = await fetch(`${API_URL}/predict`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(patient),
    });
  } catch {
    throw new ApiError('Não foi possível conectar à API. Verifique se o back-end está rodando.');
  }

  const body = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new ApiError(body.message || `Erro ${response.status} ao consultar a API.`, body.errors);
  }
  return body;
}
