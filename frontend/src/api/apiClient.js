const API_BASE = 'https://ai-data-assistant-am5u.onrender.com'

export const uploadDataset = async (file) => {
  const formData = new FormData()
  formData.append('file', file)

  const response = await fetch(`${API_BASE}/datasets/upload`, {
    method: 'POST',
    body: formData,
  })

  if (!response.ok) {
    const err = await response.json()
    throw new Error(err.error || 'Failed to upload dataset')
  }
  return response.json()
}

export const analyzeData = async (datasetId, question) => {
  const response = await fetch(`${API_BASE}/chat/analyze`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ dataset_id: datasetId, question }),
  })

  if (!response.ok) {
    const err = await response.json()
    throw new Error(err.error || 'Failed to analyze data')
  }
  return response.json()
}
