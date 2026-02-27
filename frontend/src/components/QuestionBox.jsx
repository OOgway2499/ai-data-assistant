import React, { useState } from 'react';

const QuestionBox = ({ onAskQuestion, loading, disabled }) => {
  const [question, setQuestion] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (question.trim() && !disabled && !loading) {
      onAskQuestion(question);
    }
  };

  return (
    <div className="card">
      <h2>2. Ask a Question</h2>

      <form onSubmit={handleSubmit}>
        <input
          type="text"
          className="input"
          placeholder="e.g. What is the average sales per region?"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          disabled={disabled || loading}
        />

        <button
          type="submit"
          className="btn"
          disabled={!question.trim() || disabled || loading}
          style={{ width: '100%' }}
        >
          {loading ? 'Analyzing...' : 'Ask AI'}
        </button>
      </form>
    </div>
  );
};

export default QuestionBox;
