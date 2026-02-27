import React, { useState } from 'react';
import { uploadDataset } from '../api/apiClient';

const UploadBox = ({ onUploadSuccess }) => {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.name.endsWith('.csv')) {
      setFile(selectedFile);
      setError('');
    } else {
      setFile(null);
      setError('Please select a valid CSV file.');
    }
  };

  const handleUpload = async () => {
    if (!file) return;

    setLoading(true);
    setError('');

    try {
      const response = await uploadDataset(file);
      onUploadSuccess(response.dataset_id, file.name);
    } catch (err) {
      setError(err.message || 'Error uploading file');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">
      <h2>1. Upload Dataset</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '1rem' }}>Upload your CSV data to begin analysis.</p>

      <input
        type="file"
        accept=".csv"
        onChange={handleFileChange}
        className="input"
        style={{ padding: '0.5rem' }}
      />

      {error && <div className="error-message">{error}</div>}

      <button
        className="btn"
        onClick={handleUpload}
        disabled={!file || loading}
        style={{ marginTop: '1rem', width: '100%' }}
      >
        {loading ? 'Uploading...' : 'Upload Data'}
      </button>
    </div>
  );
};

export default UploadBox;
