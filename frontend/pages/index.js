import Link from 'next/link';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="max-w-7xl mx-auto px-4 py-20">
        <div className="text-center mb-16">
          <h1 className="text-5xl font-bold text-gray-900 mb-4">
            GenAI Interview Assistant
          </h1>
          <p className="text-xl text-gray-600 mb-8">
            AI-powered resume screening using embeddings and semantic similarity
          </p>
        </div>

        <div className="grid md:grid-cols-2 gap-8 max-w-4xl mx-auto">
          {/* Interviewer Card */}
          <div className="bg-white rounded-lg shadow-lg p-8 hover:shadow-xl transition">
            <div className="text-4xl mb-4">👔</div>
            <h2 className="text-2xl font-bold mb-4 text-gray-900">For Recruiters</h2>
            <p className="text-gray-600 mb-6">
              Create job descriptions and screen candidates using AI-powered resume analysis.
            </p>
            <ul className="text-sm text-gray-600 mb-8 space-y-2">
              <li>✓ Create job postings</li>
              <li>✓ Define required skills</li>
              <li>✓ View candidate screening results</li>
            </ul>
            <Link
              href="/register?role=interviewer"
              className="bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700 inline-block"
            >
              Get Started as Recruiter
            </Link>
          </div>

          {/* Interviewee Card */}
          <div className="bg-white rounded-lg shadow-lg p-8 hover:shadow-xl transition">
            <div className="text-4xl mb-4">📄</div>
            <h2 className="text-2xl font-bold mb-4 text-gray-900">For Candidates</h2>
            <p className="text-gray-600 mb-6">
              Upload your resume and get instant AI-powered screening results.
            </p>
            <ul className="text-sm text-gray-600 mb-8 space-y-2">
              <li>✓ Upload resume</li>
              <li>✓ Get similarity score</li>
              <li>✓ View skill match report</li>
            </ul>
            <Link
              href="/register?role=interviewee"
              className="bg-green-600 text-white px-6 py-2 rounded hover:bg-green-700 inline-block"
            >
              Get Started as Candidate
            </Link>
          </div>
        </div>

        {/* Features Section */}
        <div className="mt-20 bg-white rounded-lg shadow-lg p-8">
          <h3 className="text-2xl font-bold mb-8 text-center text-gray-900">
            How It Works
          </h3>
          <div className="grid md:grid-cols-4 gap-6">
            <div className="text-center">
              <div className="bg-blue-100 rounded-full w-12 h-12 flex items-center justify-center mx-auto mb-4 text-xl font-bold text-blue-600">
                1
              </div>
              <h4 className="font-bold mb-2">Upload Resume</h4>
              <p className="text-sm text-gray-600">Candidates upload their PDF resume</p>
            </div>
            <div className="text-center">
              <div className="bg-blue-100 rounded-full w-12 h-12 flex items-center justify-center mx-auto mb-4 text-xl font-bold text-blue-600">
                2
              </div>
              <h4 className="font-bold mb-2">Extract Text</h4>
              <p className="text-sm text-gray-600">System extracts and cleans resume text</p>
            </div>
            <div className="text-center">
              <div className="bg-blue-100 rounded-full w-12 h-12 flex items-center justify-center mx-auto mb-4 text-xl font-bold text-blue-600">
                3
              </div>
              <h4 className="font-bold mb-2">Generate Embeddings</h4>
              <p className="text-sm text-gray-600">AI creates semantic embeddings</p>
            </div>
            <div className="text-center">
              <div className="bg-blue-100 rounded-full w-12 h-12 flex items-center justify-center mx-auto mb-4 text-xl font-bold text-blue-600">
                4
              </div>
              <h4 className="font-bold mb-2">Get Results</h4>
              <p className="text-sm text-gray-600">Receive similarity score and report</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
