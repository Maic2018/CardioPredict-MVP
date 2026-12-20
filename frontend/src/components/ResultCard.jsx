import Alert from 'react-bootstrap/Alert';
import Card from 'react-bootstrap/Card';

function Placeholder() {
  return (
    <div className="text-center text-secondary py-4">
      <i className="bi bi-clipboard2-pulse result-placeholder-icon" />
      <p className="mt-3 mb-0">
        Preencha os dados clínicos e clique em <strong>Analisar paciente</strong> para ver a
        predição do modelo.
      </p>
    </div>
  );
}

function Prediction({ result }) {
  const positive = result.prediction === 1;
  const percent = Math.round(result.probability * 1000) / 10;
  const tone = positive ? 'danger' : 'success';

  return (
    <div className="text-center" aria-live="polite">
      <div className={`result-badge result-badge-${tone}`}>
        <i className={`bi ${positive ? 'bi-heartbreak' : 'bi-heart'}`} />
      </div>
      <p className="text-secondary small text-uppercase fw-semibold mb-1 mt-3">Predição</p>
      <h3 className={`h4 text-${tone} mb-4`}>{result.label}</h3>

      <div className="d-flex justify-content-between small mb-1">
        <span className="text-secondary">Probabilidade de doença</span>
        <strong>{percent.toLocaleString('pt-BR')}%</strong>
      </div>
      <div className="probability-track" role="img" aria-label={`Probabilidade de doença: ${percent}%`}>
        <div className={`probability-fill bg-${tone}`} style={{ width: `${percent}%` }} />
        <div className="probability-cut" title="Limite de decisão (50%)" />
      </div>
      <div className="d-flex justify-content-between small text-secondary mt-1">
        <span>0%</span>
        <span>50%</span>
        <span>100%</span>
      </div>
    </div>
  );
}

export default function ResultCard({ result, error }) {
  return (
    <Card className="app-card result-card">
      <Card.Body className="p-4">
        <h2 className="h5 mb-4">Resultado</h2>
        {error && <Alert variant="danger">{error}</Alert>}
        {result ? <Prediction result={result} /> : !error && <Placeholder />}
        <hr className="my-4" />
        <p className="small text-secondary mb-0">
          <i className="bi bi-shield-lock me-1" />
          Os dados informados são usados só para esta predição e não são armazenados.
        </p>
        <p className="small text-secondary mb-0 mt-2">
          <i className="bi bi-exclamation-triangle me-1" />
          Projeto acadêmico. Este resultado <strong>não</strong> substitui avaliação médica.
        </p>
      </Card.Body>
    </Card>
  );
}
