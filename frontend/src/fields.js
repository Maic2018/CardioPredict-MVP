// Definição dos campos do formulário. Espelha a validação do back-end
// (backend/schemas.py): mesmas faixas, categorias e campos opcionais.

export const SECTIONS = [
  {
    title: 'Dados do paciente',
    icon: 'bi-person',
    fields: [
      { name: 'age', label: 'Idade', unit: 'anos', type: 'number', min: 18, max: 100, step: 1 },
      {
        name: 'sex',
        label: 'Sexo',
        type: 'select',
        options: [
          { value: 0, label: 'Feminino' },
          { value: 1, label: 'Masculino' },
        ],
      },
      { name: 'trestbps', label: 'Pressão arterial em repouso', unit: 'mm Hg', type: 'number', min: 80, max: 220, step: 1 },
      { name: 'chol', label: 'Colesterol sérico', unit: 'mg/dl', type: 'number', min: 100, max: 600, step: 1 },
      {
        name: 'fbs',
        label: 'Glicemia em jejum > 120 mg/dl',
        type: 'select',
        options: [
          { value: 0, label: 'Não' },
          { value: 1, label: 'Sim' },
        ],
      },
    ],
  },
  {
    title: 'Sintomas e eletrocardiograma',
    icon: 'bi-activity',
    fields: [
      {
        name: 'cp',
        label: 'Tipo de dor no peito',
        type: 'select',
        options: [
          { value: 1, label: 'Angina típica' },
          { value: 2, label: 'Angina atípica' },
          { value: 3, label: 'Dor não anginosa' },
          { value: 4, label: 'Assintomático' },
        ],
      },
      {
        name: 'restecg',
        label: 'ECG em repouso',
        type: 'select',
        options: [
          { value: 0, label: 'Normal' },
          { value: 1, label: 'Anormalidade de onda ST-T' },
          { value: 2, label: 'Hipertrofia ventricular esquerda' },
        ],
      },
    ],
  },
  {
    title: 'Teste de esforço',
    icon: 'bi-heart-pulse',
    fields: [
      { name: 'thalach', label: 'Frequência cardíaca máxima', unit: 'bpm', type: 'number', min: 60, max: 220, step: 1 },
      {
        name: 'exang',
        label: 'Angina induzida por exercício',
        type: 'select',
        options: [
          { value: 0, label: 'Não' },
          { value: 1, label: 'Sim' },
        ],
      },
      { name: 'oldpeak', label: 'Depressão do segmento ST', unit: 'mm', type: 'number', min: 0, max: 7, step: 0.1 },
      {
        name: 'slope',
        label: 'Inclinação do segmento ST',
        type: 'select',
        options: [
          { value: 1, label: 'Ascendente' },
          { value: 2, label: 'Plana' },
          { value: 3, label: 'Descendente' },
        ],
      },
    ],
  },
  {
    title: 'Exames especializados',
    icon: 'bi-clipboard2-pulse',
    hint: 'Opcionais: se não informados, o modelo estima a partir dos dados de treino.',
    fields: [
      {
        name: 'ca',
        label: 'Vasos coloridos por fluoroscopia',
        type: 'select',
        optional: true,
        options: [0, 1, 2, 3].map((v) => ({ value: v, label: String(v) })),
      },
      {
        name: 'thal',
        label: 'Cintilografia com tálio',
        type: 'select',
        optional: true,
        options: [
          { value: 3, label: 'Normal' },
          { value: 6, label: 'Defeito fixo' },
          { value: 7, label: 'Defeito reversível' },
        ],
      },
    ],
  },
];

export const ALL_FIELDS = SECTIONS.flatMap((section) => section.fields);

export const EMPTY_FORM = Object.fromEntries(ALL_FIELDS.map((f) => [f.name, '']));

// Pacientes fictícios para demonstração (os mesmos usados no notebook).
export const EXAMPLES = {
  low: {
    age: 45, sex: 0, cp: 3, trestbps: 120, chol: 210, fbs: 0, restecg: 0,
    thalach: 170, exang: 0, oldpeak: 0, slope: 1, ca: 0, thal: 3,
  },
  high: {
    age: 62, sex: 1, cp: 4, trestbps: 150, chol: 280, fbs: 1, restecg: 2,
    thalach: 115, exang: 1, oldpeak: 2.6, slope: 2, ca: 2, thal: 7,
  },
};
