import { useState } from 'react';
import Col from 'react-bootstrap/Col';
import Container from 'react-bootstrap/Container';
import Row from 'react-bootstrap/Row';

import { predict } from './api/client';
import PatientForm from './components/PatientForm';
import ResultCard from './components/ResultCard';
import { ALL_FIELDS, EMPTY_FORM, EXAMPLES } from './fields';

/** Converte os valores do formulário (strings) para o JSON esperado pela API. */
function toPayload(values) {
  return Object.fromEntries(
    ALL_FIELDS.map(({ name }) => [name, values[name] === '' ? null : Number(values[name])]),
  );
}

export default function App() {
  const [values, setValues] = useState(EMPTY_FORM);
  const [fieldErrors, setFieldErrors] = useState({});
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const resetOutput = () => {
    setFieldErrors({});
    setResult(null);
    setError('');
  };

  const handleChange = (name, value) => {
    setValues((current) => ({ ...current, [name]: value }));
    setFieldErrors(({ [name]: _removed, ...rest }) => rest);
    setResult(null);
  };

  const handleExample = (kind) => {
    resetOutput();
    setValues(Object.fromEntries(Object.entries(EXAMPLES[kind]).map(([k, v]) => [k, String(v)])));
  };

  const handleClear = () => {
    resetOutput();
    setValues(EMPTY_FORM);
  };

  const handleSubmit = async () => {
    resetOutput();
    setLoading(true);
    try {
      setResult(await predict(toPayload(values)));
    } catch (err) {
      setFieldErrors(err.fieldErrors || {});
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="d-flex flex-column min-vh-100">
      <header className="app-header">
        <Container className="d-flex align-items-center gap-3 py-3">
          <span className="brand-mark">
            <i className="bi bi-heart-pulse-fill" />
          </span>
          <div>
            <h1 className="h5 mb-0 fw-bold">CardioPredict</h1>
            <small className="text-secondary">Predição de doença cardíaca com machine learning</small>
          </div>
        </Container>
      </header>

      <main className="flex-grow-1 py-4 py-md-5">
        <Container>
          <Row className="g-4">
            <Col lg={8}>
              <PatientForm
                values={values}
                errors={fieldErrors}
                loading={loading}
                onChange={handleChange}
                onSubmit={handleSubmit}
                onExample={handleExample}
                onClear={handleClear}
              />
            </Col>
            <Col lg={4}>
              <div className="sticky-lg-top result-sticky">
                <ResultCard result={result} error={error} />
              </div>
            </Col>
          </Row>
        </Container>
      </main>

      <footer className="py-4">
        <Container className="text-center small text-secondary">
          MVP – Engenharia de Sistemas de Software Inteligentes · PUC-Rio · Modelo SVM treinado
          no dataset Heart Disease (UCI)
        </Container>
      </footer>
    </div>
  );
}
