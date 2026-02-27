import React from 'react';

const ResultView = ({ data, error }) => {
  if (error) {
    return (
      <div className="card" style={{ borderLeft: '4px solid var(--error-color)' }}>
        <h2 style={{ color: 'var(--error-color)' }}>Error</h2>
        <p>{error}</p>
      </div>
    );
  }

  if (!data) return null;

  const response = data.response || {};

  return (
    <div className="card" style={{ borderLeft: '4px solid var(--success-color)' }}>
      <h2>3. Analysis Results</h2>

      {response.analysis && (
        <div style={{ marginBottom: '1.5rem' }}>
          <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>Analysis</h3>
          <p>{response.analysis}</p>
        </div>
      )}

      {response.recommended_chart && (
        <div style={{ marginBottom: '1.5rem' }}>
          <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>Recommended Chart</h3>
          <p>{response.recommended_chart}</p>
        </div>
      )}

      {Array.isArray(response.columns_used) && (
        <div style={{ marginBottom: '1.5rem' }}>
          <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>Columns Used</h3>
          <p>{response.columns_used.length ? response.columns_used.join(', ') : 'none'}</p>
        </div>
      )}

      {response.insights && (
        <div style={{ marginBottom: '1.5rem' }}>
          <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>Key Insights</h3>
          <ul style={{ paddingLeft: '1.5rem' }}>
            {response.insights.map((insight, idx) => (
              <li key={idx} style={{ marginBottom: '0.25rem' }}>{insight}</li>
            ))}
          </ul>
        </div>
      )}

      {response.data_summary && (
        <div style={{ marginBottom: '1.5rem' }}>
          <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>Summary</h3>
          <p>{response.data_summary}</p>
        </div>
      )}

      <div style={{ marginTop: '1rem' }}>
        <h3 style={{ fontSize: '1rem', marginBottom: '0.5rem' }}>Raw JSON Response</h3>
        <pre className="json-view">
          {JSON.stringify(response, null, 2)}
        </pre>
      </div>
    </div>
  );
};

export default ResultView;
