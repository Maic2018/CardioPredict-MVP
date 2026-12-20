import Button from 'react-bootstrap/Button';
import Card from 'react-bootstrap/Card';
import Col from 'react-bootstrap/Col';
import Form from 'react-bootstrap/Form';
import InputGroup from 'react-bootstrap/InputGroup';
import Row from 'react-bootstrap/Row';
import Spinner from 'react-bootstrap/Spinner';

import { SECTIONS } from '../fields';

function FieldInput({ field, value, error, onChange }) {
  const id = `field-${field.name}`;
  const handleChange = (event) => onChange(field.name, event.target.value);

  const control =
    field.type === 'select' ? (
      <Form.Select id={id} value={value} onChange={handleChange} isInvalid={!!error}>
        <option value="">{field.optional ? 'Não informado' : 'Selecione...'}</option>
        {field.options.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </Form.Select>
    ) : (
      <Form.Control
        id={id}
        type="number"
        inputMode="decimal"
        min={field.min}
        max={field.max}
        step={field.step}
        placeholder={`${field.min}–${field.max}`}
        value={value}
        onChange={handleChange}
        isInvalid={!!error}
      />
    );

  return (
    <Form.Group as={Col} md={6} className="mb-3">
      <Form.Label htmlFor={id} className="field-label">
        {field.label}
        {field.optional && <span className="text-secondary fw-normal"> (opcional)</span>}
      </Form.Label>
      <InputGroup hasValidation>
        {control}
        {field.unit && <InputGroup.Text>{field.unit}</InputGroup.Text>}
        <Form.Control.Feedback type="invalid">{error}</Form.Control.Feedback>
      </InputGroup>
    </Form.Group>
  );
}

export default function PatientForm({ values, errors, loading, onChange, onSubmit, onExample, onClear }) {
  const handleSubmit = (event) => {
    event.preventDefault();
    onSubmit();
  };

  return (
    <Card className="app-card">
      <Card.Body className="p-4">
        <div className="d-flex flex-wrap gap-2 justify-content-between align-items-center mb-4">
          <h2 className="h5 mb-0">Dados clínicos</h2>
          <div className="d-flex flex-wrap gap-2">
            <Button size="sm" variant="outline-secondary" onClick={() => onExample('low')}>
              <i className="bi bi-person-check me-1" /> Exemplo: baixo risco
            </Button>
            <Button size="sm" variant="outline-secondary" onClick={() => onExample('high')}>
              <i className="bi bi-person-exclamation me-1" /> Exemplo: alto risco
            </Button>
          </div>
        </div>

        <Form noValidate onSubmit={handleSubmit}>
          {SECTIONS.map((section) => (
            <fieldset key={section.title} className="form-section">
              <legend className="section-title">
                <i className={`bi ${section.icon} me-2`} />
                {section.title}
              </legend>
              {section.hint && <p className="small text-secondary mb-3">{section.hint}</p>}
              <Row>
                {section.fields.map((field) => (
                  <FieldInput
                    key={field.name}
                    field={field}
                    value={values[field.name]}
                    error={errors[field.name]}
                    onChange={onChange}
                  />
                ))}
              </Row>
            </fieldset>
          ))}

          <div className="d-flex gap-2 justify-content-end pt-2">
            <Button variant="link" className="text-secondary" onClick={onClear} disabled={loading}>
              Limpar
            </Button>
            <Button type="submit" variant="primary" disabled={loading}>
              {loading ? (
                <Spinner size="sm" animation="border" className="me-2" />
              ) : (
                <i className="bi bi-cpu me-2" />
              )}
              Analisar paciente
            </Button>
          </div>
        </Form>
      </Card.Body>
    </Card>
  );
}
