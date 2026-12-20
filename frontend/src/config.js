// URL base da API. Pode ser sobrescrita pela variável de ambiente do Vite
// (arquivo .env.local ou --build-arg no Docker).
export const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';
