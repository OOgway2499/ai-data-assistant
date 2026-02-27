import React, { useState } from 'react'
import UploadBox from './components/UploadBox'
import QuestionBox from './components/QuestionBox'
import ResultView from './components/ResultView'
import { analyzeData } from './api/apiClient'

function App() {
    const [datasetId, setDatasetId] = useState(null)
    const [filename, setFilename] = useState('')
    const [analysisResult, setAnalysisResult] = useState(null)
    const [loadingAnalysis, setLoadingAnalysis] = useState(false)
    const [analysisError, setAnalysisError] = useState('')

    const handleUploadSuccess = (id, name) => {
        setDatasetId(id)
        setFilename(name)
        // Clear previous results on new upload
        setAnalysisResult(null)
        setAnalysisError('')
    }

    const handleAskQuestion = async (question) => {
        setLoadingAnalysis(true)
        setAnalysisError('')
        setAnalysisResult(null)

        try {
            const result = await analyzeData(datasetId, question)
            setAnalysisResult(result)
        } catch (err) {
            setAnalysisError(err.message || 'Failed to retrieve analysis')
        } finally {
            setLoadingAnalysis(false)
        }
    }

    return (
        <div className="container">
            <h1>AI Data Assistant</h1>

            <div style={{ display: 'grid', gap: '2rem', gridTemplateColumns: '1fr' }}>
                <UploadBox onUploadSuccess={handleUploadSuccess} />

                {datasetId && (
                    <div className="file-info">
                        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                            <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
                            <polyline points="22 4 12 14.01 9 11.01"></polyline>
                        </svg>
                        Active Dataset: <strong>{filename}</strong> (ID: {datasetId})
                    </div>
                )}

                <QuestionBox
                    onAskQuestion={handleAskQuestion}
                    loading={loadingAnalysis}
                    disabled={!datasetId}
                />

                {(analysisResult || analysisError) && (
                    <ResultView data={analysisResult} error={analysisError} />
                )}
            </div>
        </div>
    )
}

export default App
