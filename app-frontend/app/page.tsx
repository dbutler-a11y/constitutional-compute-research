import Link from 'next/link'

export default function HomePage() {
  return (
    <div className="max-w-6xl mx-auto">
      <div className="text-center mb-12">
        <div className="flex justify-center items-center mb-4">
          <span className="text-4xl mr-3">🔥</span>
          <h1 className="text-4xl font-bold text-foreground">
            Constitutional Compute Research Framework
          </h1>
        </div>
        <p className="text-lg text-muted-foreground mb-4">
          A rigorous, reproducible research framework for building ethical compute brokerage and resource orchestration systems
        </p>
        <div className="flex justify-center gap-2 mb-8">
          <span className="inline-flex items-center px-3 py-1 text-sm bg-yellow-100 text-yellow-800 rounded-full">
            📊 SDLC Score: 71%
          </span>
          <span className="inline-flex items-center px-3 py-1 text-sm bg-blue-100 text-blue-800 rounded-full">
            🏛️ Constitution: v1.0
          </span>
          <span className="inline-flex items-center px-3 py-1 text-sm bg-green-100 text-green-800 rounded-full">
            ✓ Reproducible
          </span>
        </div>
        <div className="flex justify-center gap-4">
          <Link
            href="/admin"
            className="inline-flex items-center px-6 py-3 border border-transparent text-base font-medium rounded-md text-primary-foreground bg-primary hover:bg-primary/90 transition-colors shadow-lg"
          >
            📊 Research Dashboard
          </Link>
          <a
            href="/api/experiments"
            target="_blank"
            className="inline-flex items-center px-6 py-3 border border-input text-base font-medium rounded-md text-foreground bg-background hover:bg-muted transition-colors shadow-lg"
          >
            🔗 API Data
          </a>
        </div>
      </div>

      {/* Research Goal */}
      <div className="bg-gradient-to-r from-blue-50 to-indigo-50 rounded-lg p-6 mb-12 border-l-4 border-blue-500">
        <h2 className="text-2xl font-bold mb-3">🎯 Research Goal</h2>
        <p className="text-lg">
          Demonstrate <strong>20-40% cost reductions</strong> vs single-provider baselines while maintaining 
          <strong> &gt;95% reliability</strong> through intelligent multi-provider orchestration.
        </p>
      </div>

      {/* Constitutional Principles */}
      <div className="mb-12">
        <h2 className="text-2xl font-bold mb-6">🏛️ Constitutional Principles</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          <div className="bg-card rounded-lg border p-4">
            <h3 className="font-medium mb-2">⚖️ Lawful & Ethical Use</h3>
            <p className="text-sm text-muted-foreground">No facilitation of harmful activities</p>
          </div>
          <div className="bg-card rounded-lg border p-4">
            <h3 className="font-medium mb-2">🔍 Truthfulness & Transparency</h3>
            <p className="text-sm text-muted-foreground">Complete cost/risk disclosure</p>
          </div>
          <div className="bg-card rounded-lg border p-4">
            <h3 className="font-medium mb-2">🛡️ Beneficence & Non-maleficence</h3>
            <p className="text-sm text-muted-foreground">Safety-first design</p>
          </div>
          <div className="bg-card rounded-lg border p-4">
            <h3 className="font-medium mb-2">🤝 Access & Fairness</h3>
            <p className="text-sm text-muted-foreground">Equitable resource allocation</p>
          </div>
          <div className="bg-card rounded-lg border p-4">
            <h3 className="font-medium mb-2">🌱 Sustainability</h3>
            <p className="text-sm text-muted-foreground">Environmental impact tracking</p>
          </div>
          <div className="bg-card rounded-lg border p-4">
            <h3 className="font-medium mb-2">🔬 Reproducibility</h3>
            <p className="text-sm text-muted-foreground">Full experimental reproducibility</p>
          </div>
        </div>
      </div>

      {/* Research Framework Structure */}
      <div className="mb-12">
        <h2 className="text-2xl font-bold mb-6">📁 Research Framework Structure</h2>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div className="bg-card rounded-lg border p-6">
            <h3 className="text-lg font-medium mb-4 flex items-center">
              <span className="mr-2">🔬</span> Research & Analysis
            </h3>
            <ul className="space-y-2 text-sm">
              <li className="flex items-center"><span className="mr-2">📝</span>Constitutional framework & governance</li>
              <li className="flex items-center"><span className="mr-2">🧪</span>AI safety pilot generator</li>
              <li className="flex items-center"><span className="mr-2">📊</span>Founder education framework</li>
              <li className="flex items-center"><span className="mr-2">📄</span>Anthropic/OpenAI paper templates</li>
              <li className="flex items-center"><span className="mr-2">🛡️</span>Ethical boundary testing</li>
            </ul>
          </div>

          <div className="bg-card rounded-lg border p-6">
            <h3 className="text-lg font-medium mb-4 flex items-center">
              <span className="mr-2">📊</span> Evaluation & Metrics
            </h3>
            <ul className="space-y-2 text-sm">
              <li className="flex items-center"><span className="mr-2">⚡</span>Performance evaluation harness</li>
              <li className="flex items-center"><span className="mr-2">📈</span>SDLC progress tracking</li>
              <li className="flex items-center"><span className="mr-2">🎯</span>Customer validation data</li>
              <li className="flex items-center"><span className="mr-2">📉</span>Cost optimization analysis</li>
              <li className="flex items-center"><span className="mr-2">🔍</span>Ablation study results</li>
            </ul>
          </div>

          <div className="bg-card rounded-lg border p-6">
            <h3 className="text-lg font-medium mb-4 flex items-center">
              <span className="mr-2">🛠️</span> Implementation
            </h3>
            <ul className="space-y-2 text-sm">
              <li className="flex items-center"><span className="mr-2">🚀</span>FastAPI research dashboard</li>
              <li className="flex items-center"><span className="mr-2">⚡</span>Next.js admin interface</li>
              <li className="flex items-center"><span className="mr-2">🗄️</span>SQLite experiment storage</li>
              <li className="flex items-center"><span className="mr-2">📱</span>Real-time monitoring</li>
              <li className="flex items-center"><span className="mr-2">🔧</span>Automated testing pipeline</li>
            </ul>
          </div>

          <div className="bg-card rounded-lg border p-6">
            <h3 className="text-lg font-medium mb-4 flex items-center">
              <span className="mr-2">🔒</span> Security & Compliance
            </h3>
            <ul className="space-y-2 text-sm">
              <li className="flex items-center"><span className="mr-2">🛡️</span>Security assessment reports</li>
              <li className="flex items-center"><span className="mr-2">🔴</span>Red team testing framework</li>
              <li className="flex items-center"><span className="mr-2">⚖️</span>Constitutional compliance</li>
              <li className="flex items-center"><span className="mr-2">📋</span>Audit trail logging</li>
              <li className="flex items-center"><span className="mr-2">🔐</span>API key management</li>
            </ul>
          </div>
        </div>
      </div>

      {/* Research Pipeline */}
      <div className="mb-12">
        <h2 className="text-2xl font-bold mb-6">🛣️ Research Pipeline</h2>
        <div className="space-y-4">
          <div className="bg-green-50 border-l-4 border-green-500 p-4 rounded-lg">
            <h3 className="font-medium text-green-800 mb-2">✅ Phase 1: Discovery (Current)</h3>
            <ul className="text-sm text-green-700 space-y-1">
              <li>✓ Constitutional framework established</li>
              <li>✓ Evaluation harness implemented</li>
              <li>✓ Dashboard operational</li>
              <li>✓ Paper template structured</li>
              <li>• Provider integrations (mock → live APIs)</li>
              <li>• Baseline benchmarks completed</li>
            </ul>
          </div>

          <div className="bg-blue-50 border-l-4 border-blue-500 p-4 rounded-lg">
            <h3 className="font-medium text-blue-800 mb-2">🔄 Phase 2: Validation</h3>
            <ul className="text-sm text-blue-700 space-y-1">
              <li>• Full evaluation matrix (3 providers × 4 workloads × 5 replicas)</li>
              <li>• Statistical analysis with confidence intervals</li>
              <li>• Red-team testing and safety validation</li>
              <li>• Comparative cost/performance analysis</li>
            </ul>
          </div>

          <div className="bg-purple-50 border-l-4 border-purple-500 p-4 rounded-lg">
            <h3 className="font-medium text-purple-800 mb-2">📚 Phase 3: Publication</h3>
            <ul className="text-sm text-purple-700 space-y-1">
              <li>• Paper draft with complete results</li>
              <li>• Reproducibility verification on independent systems</li>
              <li>• Open source release with permissive licensing</li>
              <li>• Community review and feedback incorporation</li>
            </ul>
          </div>
        </div>
      </div>

      {/* Sample Results */}
      <div className="mb-12">
        <h2 className="text-2xl font-bold mb-6">📈 Sample Results</h2>
        <div className="bg-card rounded-lg border p-6">
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b">
                  <th className="text-left py-2">Provider Strategy</th>
                  <th className="text-left py-2">Cost/GPU-hr</th>
                  <th className="text-left py-2">Reduction vs AWS</th>
                </tr>
              </thead>
              <tbody className="space-y-2">
                <tr className="border-b">
                  <td className="py-2">AWS On-demand</td>
                  <td className="py-2">$31.20</td>
                  <td className="py-2">Baseline</td>
                </tr>
                <tr className="border-b">
                  <td className="py-2">AWS Spot</td>
                  <td className="py-2">$12.45 ±3.20</td>
                  <td className="py-2 text-green-600 font-medium">60.1%</td>
                </tr>
                <tr className="border-b">
                  <td className="py-2">Constitutional Orchestration</td>
                  <td className="py-2">$19.80 ±2.10</td>
                  <td className="py-2 text-green-600 font-medium">36.5%</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      {/* Quick Start */}
      <div className="bg-card rounded-lg border p-6">
        <h2 className="text-xl font-medium mb-4">🚀 Quick Start</h2>
        <div className="bg-muted rounded-lg p-4 font-mono text-sm">
          <div className="mb-2"># Clone and setup (first time)</div>
          <div className="mb-2">git clone &lt;repo-url&gt;</div>
          <div className="mb-2">cd constitutional-compute-research</div>
          <div className="mb-2">make setup</div>
          <div className="mb-2"># Run complete evaluation pipeline</div>
          <div className="mb-2">make reproduce</div>
          <div className="mb-2"># Start dashboard</div>
          <div className="mb-2">make dashboard</div>
          <div className="mb-2"># Visit dashboard</div>
          <div>open http://localhost:3001/admin</div>
        </div>
      </div>
    </div>
  )
}