import { useState, useEffect } from 'react';
import ProtectedRoute from '../../components/ProtectedRoute';
import { resumeAPI, jobAPI } from '../../utils/api';

export default function IntervieweeDashboard() {
  const [resumes, setResumes] = useState([]);
  const [jobs, setJobs] = useState([]);
  const [screeningResults, setScreeningResults] = useState({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [selectedFile, setSelectedFile] = useState(null);
  const [selectedJobId, setSelectedJobId] = useState('');
  const [expandedResume, setExpandedResume] = useState(null);

  useEffect(() => {
    fetchResumes();
    fetchJobs();
  }, []);

  const fetchResumes = async () => {
    try {
      const response = await resumeAPI.getMyResumes();
      setResumes(response.data);
      
      // Fetch screening results for each resume
      for (const resume of response.data) {
        try {
          const results = await resumeAPI.getScreeningResults(resume.id);
          setScreeningResults((prev) => ({
            ...prev,
            [resume.id]: results.data,
          }));
        } catch (err) {
          // No results yet
        }
      }
    } catch (err) {
      setError('Failed to fetch resumes');
    }
  };

  const fetchJobs = async () => {
    try {
      const response = await jobAPI.getJobs();
      setJobs(response.data);
    } catch (err) {
      // Jobs might not be available
    }
  };

  const handleFileChange = (e) => {
    setSelectedFile(e.target.files[0]);
  };

  const handleUploadResume = async (e) => {
    e.preventDefault();
    if (!selectedFile) {
      setError('Please select a file');
      return;
    }

    setLoading(true);
    setError('');

    try {
      await resumeAPI.uploadResume(selectedFile);
      setSelectedFile(null);
      fetchResumes();
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to upload resume');
    } finally {
      setLoading(false);
    }
  };

  const handleScreenResume = async (resumeId) => {
    if (!selectedJobId) {
      setError('Please select a job description');
      return;
    }

    setLoading(true);
    setError('');

    try {
      await resumeAPI.screenResume({
        resume_id: resumeId,
        jd_id: parseInt(selectedJobId),
      });
      fetchResumes();
      setSelectedJobId('');
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to screen resume');
    } finally {
      setLoading(false);
    }
  };

  return (
    <ProtectedRoute requiredRole="interviewee">
      <div className="min-h-screen bg-gray-50 py-12 px-4">
        <div className="max-w-6xl mx-auto">
          <h1 className="text-4xl font-bold text-gray-900 mb-8">Candidate Dashboard</h1>

          {error && (
            <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
              {error}
            </div>
          )}

          {/* Upload Resume Section */}
          <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
            <h2 className="text-2xl font-bold mb-6">Upload Resume</h2>
            <form onSubmit={handleUploadResume} className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Select PDF Resume
                </label>
                <input
                  type="file"
                  accept=".pdf"
                  onChange={handleFileChange}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg"
                />
              </div>
              <button
                type="submit"
                disabled={loading || !selectedFile}
                className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 disabled:bg-gray-400"
              >
                {loading ? 'Uploading...' : 'Upload Resume'}
              </button>
            </form>
          </div>

          {/* Resumes List */}
          <div className="space-y-6">
            <h2 className="text-2xl font-bold text-gray-900">Your Resumes</h2>
            {resumes.length === 0 ? (
              <div className="bg-white rounded-lg shadow p-8 text-center">
                <p className="text-gray-600">No resumes uploaded yet.</p>
              </div>
            ) : (
              resumes.map((resume) => (
                <div key={resume.id} className="bg-white rounded-lg shadow-lg p-6">
                  <div className="flex justify-between items-start mb-4">
                    <div>
                      <h3 className="text-xl font-bold text-gray-900">
                        Resume #{resume.id}
                      </h3>
                      <p className="text-gray-600 text-sm">
                        Uploaded: {new Date(resume.created_at).toLocaleDateString()}
                      </p>
                    </div>
                    <button
                      onClick={() =>
                        setExpandedResume(expandedResume === resume.id ? null : resume.id)
                      }
                      className="text-blue-600 hover:underline"
                    >
                      {expandedResume === resume.id ? 'Hide' : 'Show'} Details
                    </button>
                  </div>

                  {expandedResume === resume.id && (
                    <div className="mb-6 p-4 bg-gray-50 rounded-lg">
                      <h4 className="font-bold mb-2">Resume Text Preview:</h4>
                      <p className="text-gray-700 text-sm line-clamp-3">
                        {resume.extracted_text.substring(0, 300)}...
                      </p>
                    </div>
                  )}

                  {/* Screen Resume Section */}
                  <div className="border-t pt-4">
                    <h4 className="font-bold mb-3">Screen Against Job Description</h4>
                    <div className="flex gap-2 mb-4">
                      <select
                        value={selectedJobId}
                        onChange={(e) => setSelectedJobId(e.target.value)}
                        className="flex-1 px-4 py-2 border border-gray-300 rounded-lg"
                      >
                        <option value="">Select a job description...</option>
                        {jobs.map((job) => (
                          <option key={job.id} value={job.id}>
                            {job.title} - {job.company}
                          </option>
                        ))}
                      </select>
                      <button
                        onClick={() => handleScreenResume(resume.id)}
                        disabled={loading || !selectedJobId}
                        className="bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700 disabled:bg-gray-400"
                      >
                        {loading ? 'Screening...' : 'Screen'}
                      </button>
                    </div>
                  </div>

                  {/* Screening Results */}
                  {screeningResults[resume.id] && screeningResults[resume.id].length > 0 && (
                    <div className="border-t pt-4 mt-4">
                      <h4 className="font-bold mb-3">Screening Results</h4>
                      {screeningResults[resume.id].map((result) => (
                        <div
                          key={result.id}
                          className={`p-4 rounded-lg mb-3 ${
                            result.status === 'Eligible for Interview'
                              ? 'bg-green-50 border border-green-200'
                              : 'bg-red-50 border border-red-200'
                          }`}
                        >
                          <div className="flex justify-between items-start mb-2">
                            <h5 className="font-bold text-gray-900">
                              Score: {result.similarity_score.toFixed(1)}%
                            </h5>
                            <span
                              className={`px-3 py-1 rounded-full text-sm font-medium ${
                                result.status === 'Eligible for Interview'
                                  ? 'bg-green-200 text-green-800'
                                  : 'bg-red-200 text-red-800'
                              }`}
                            >
                              {result.status}
                            </span>
                          </div>
                          <div className="text-sm text-gray-700 mb-2">
                            <p className="font-medium">Matched Skills: {result.matched_skills.join(', ') || 'None'}</p>
                            <p className="font-medium">Missing Skills: {result.missing_skills.join(', ') || 'None'}</p>
                          </div>
                          <details className="text-sm">
                            <summary className="cursor-pointer text-blue-600 hover:underline">
                              View Full Report
                            </summary>
                            <pre className="mt-2 p-2 bg-white rounded text-xs overflow-auto">
                              {result.report}
                            </pre>
                          </details>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
}
