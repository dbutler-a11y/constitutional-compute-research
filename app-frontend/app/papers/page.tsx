'use client'

import Link from 'next/link'

export default function ResearchPapersPage() {
  return (
    <div className="max-w-6xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-foreground mb-4">
          📚 Research Papers & Publications
        </h1>
        <p className="text-muted-foreground">
          Academic publications and research papers from the Constitutional Compute Research Framework
        </p>
      </div>

      <div className="space-y-8">
        {/* Published Papers */}
        <div className="bg-card rounded-lg border">
          <div className="border-b p-6">
            <h2 className="text-2xl font-semibold flex items-center">
              📄 Published Papers
            </h2>
          </div>
          <div className="p-6">
            <div className="grid gap-6">
              {/* First Paper */}
              <div className="border rounded-lg p-6 hover:bg-muted/50 transition-colors">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <h3 className="text-xl font-semibold mb-2">
                      Constitutional AI Governance: A Framework for Ethical Multi-Provider Compute Orchestration
                    </h3>
                    <p className="text-sm text-muted-foreground mb-4">
                      <span className="font-medium">Published:</span> September 2025 | 
                      <span className="font-medium"> Status:</span> <span className="text-green-600">Available</span>
                    </p>
                    <p className="text-muted-foreground mb-4">
                      This paper introduces a constitutional framework for governing multi-provider AI compute orchestration, 
                      establishing seven core principles for ethical AI resource allocation while maintaining cost efficiency 
                      and reliability. We demonstrate 20-40% cost reductions versus single-provider baselines while achieving 
                      >95% reliability through intelligent orchestration governed by constitutional principles.
                    </p>
                    <div className="flex gap-2 mb-4">
                      <span className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded-full">AI Governance</span>
                      <span className="px-2 py-1 bg-green-100 text-green-800 text-xs rounded-full">Constitutional AI</span>
                      <span className="px-2 py-1 bg-purple-100 text-purple-800 text-xs rounded-full">Compute Orchestration</span>
                      <span className="px-2 py-1 bg-orange-100 text-orange-800 text-xs rounded-full">Cost Optimization</span>
                    </div>
                    <div className="flex gap-3">
                      <Link 
                        href="/papers/constitutional-ai-governance"
                        className="text-sm bg-primary text-primary-foreground px-4 py-2 rounded-md hover:bg-primary/90 transition-colors"
                      >
                        Read Full Paper
                      </Link>
                      <button className="text-sm border border-input px-4 py-2 rounded-md hover:bg-muted transition-colors">
                        Download PDF
                      </button>
                      <button className="text-sm border border-input px-4 py-2 rounded-md hover:bg-muted transition-colors">
                        Cite Paper
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Reference Papers */}
        <div className="bg-card rounded-lg border">
          <div className="border-b p-6">
            <h2 className="text-2xl font-semibold flex items-center">
              📖 Reference Framework
            </h2>
          </div>
          <div className="p-6">
            <div className="border rounded-lg p-6 bg-muted/30">
              <h3 className="text-lg font-semibold mb-2">
                Introducing LCOAI: A Standardized Economic Metric for Evaluating AI Deployment Costs
              </h3>
              <p className="text-sm text-muted-foreground mb-2">
                <span className="font-medium">Author:</span> Eliseo Curcio | 
                <span className="font-medium"> Reference Framework</span>
              </p>
              <p className="text-muted-foreground mb-4">
                This foundational paper introduces the Levelized Cost of Artificial Intelligence (LCOAI) metric, 
                providing the economic framework that inspired our constitutional compute research approach. 
                The LCOAI methodology forms the basis for our cost-benefit analyses in constitutional AI governance.
              </p>
              <div className="flex gap-2 mb-4">
                <span className="px-2 py-1 bg-yellow-100 text-yellow-800 text-xs rounded-full">LCOAI</span>
                <span className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded-full">AI Economics</span>
                <span className="px-2 py-1 bg-green-100 text-green-800 text-xs rounded-full">Cost Analysis</span>
              </div>
              <p className="text-sm text-muted-foreground italic">
                * This paper serves as the methodological foundation for our research framework
              </p>
            </div>
          </div>
        </div>

        {/* Upcoming Research */}
        <div className="bg-card rounded-lg border">
          <div className="border-b p-6">
            <h2 className="text-2xl font-semibold flex items-center">
              🚧 Research Pipeline
            </h2>
          </div>
          <div className="p-6">
            <div className="grid gap-4">
              <div className="border rounded-lg p-4 border-dashed border-muted-foreground/30">
                <h3 className="font-semibold mb-2">
                  📊 Constitutional Compute Metrics: Beyond LCOAI to Ethical Cost Assessment
                </h3>
                <p className="text-sm text-muted-foreground mb-2">
                  <span className="font-medium">Status:</span> <span className="text-yellow-600">In Development</span> | 
                  <span className="font-medium"> Expected:</span> Q1 2026
                </p>
                <p className="text-muted-foreground text-sm">
                  Extending LCOAI with constitutional compliance metrics, safety factors, and ethical governance costs.
                </p>
              </div>

              <div className="border rounded-lg p-4 border-dashed border-muted-foreground/30">
                <h3 className="font-semibold mb-2">
                  🏛️ Democratic AI: Constitutional Frameworks for Distributed Decision-Making
                </h3>
                <p className="text-sm text-muted-foreground mb-2">
                  <span className="font-medium">Status:</span> <span className="text-blue-600">Research Phase</span> | 
                  <span className="font-medium"> Expected:</span> Q2 2026
                </p>
                <p className="text-muted-foreground text-sm">
                  Exploring democratic governance mechanisms for AI systems with distributed stakeholder involvement.
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Publication Guidelines */}
        <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
          <h3 className="text-lg font-medium text-blue-900 mb-3">📝 Publication Guidelines</h3>
          <div className="text-sm text-blue-800">
            <p className="mb-3">Our research papers follow rigorous academic standards:</p>
            <ul className="list-disc list-inside space-y-1 mb-3">
              <li>Peer review through constitutional governance framework</li>
              <li>Open access with CC-BY-4.0 licensing</li>
              <li>Reproducible research with public datasets and code</li>
              <li>Constitutional compliance validation for all recommendations</li>
            </ul>
            <p className="text-xs italic">
              All papers are subject to our constitutional framework principles including transparency, 
              reproducibility, and ethical governance standards.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}