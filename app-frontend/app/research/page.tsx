'use client'

import { useState, useEffect } from 'react'

interface FileItem {
  name: string
  type: 'file' | 'directory'
  path: string
  size?: number
  modified?: string
}

export default function ResearchFilesPage() {
  const [files] = useState<FileItem[]>([
    // Research & Analysis
    { name: 'research', type: 'directory', path: '/research' },
    { name: 'founder_education_framework.py', type: 'file', path: '/research/founder_education_framework.py' },
    { name: 'ai_safety_pilot_generator.py', type: 'file', path: '/research/ai_safety_pilot_generator.py' },
    { name: 'anthropic_openai_paper_template.py', type: 'file', path: '/research/anthropic_openai_paper_template.py' },
    { name: 'ethical_boundary_testing.py', type: 'file', path: '/research/ethical_boundary_testing.py' },
    
    // Documentation
    { name: 'docs', type: 'directory', path: '/docs' },
    { name: 'README.md', type: 'file', path: '/README.md' },
    { name: 'constitution.md', type: 'file', path: '/docs/constitution.md' },
    { name: 'paper-template.md', type: 'file', path: '/docs/paper-template.md' },
    { name: 'reproducibility-guide.md', type: 'file', path: '/docs/reproducibility-guide.md' },
    
    // Evaluation & Data
    { name: 'eval', type: 'directory', path: '/eval' },
    { name: 'customer_validation.db', type: 'file', path: '/customer_validation.db' },
    { name: 'ablation_study_report.md', type: 'file', path: '/ablation_study_report.md' },
    { name: 'customer_insights_report.json', type: 'file', path: '/customer_insights_report.json' },
    
    // Security & Compliance
    { name: 'security', type: 'directory', path: '/security' },
    { name: 'red_team_testing.py', type: 'file', path: '/security/red_team_testing.py' },
    { name: 'security_assessment_report.md', type: 'file', path: '/security_assessment_report.md' },
    
    // Implementation
    { name: 'app.py', type: 'file', path: '/app.py' },
    { name: 'auto_analyze.py', type: 'file', path: '/auto_analyze.py' },
    { name: 'sdlc_analyzer.py', type: 'file', path: '/sdlc_analyzer.py' },
    { name: 'validate_environment.py', type: 'file', path: '/validate_environment.py' },
    
    // Configuration
    { name: 'Makefile', type: 'file', path: '/Makefile' },
    { name: 'requirements.txt', type: 'file', path: '/requirements.txt' },
    { name: '.env.example', type: 'file', path: '/.env.example' },
  ])

  const getFileIcon = (item: FileItem) => {
    if (item.type === 'directory') return '📁'
    if (item.name.endsWith('.py')) return '🐍'
    if (item.name.endsWith('.md')) return '📝'
    if (item.name.endsWith('.json')) return '📊'
    if (item.name.endsWith('.db')) return '🗄️'
    if (item.name.includes('Makefile')) return '🔧'
    return '📄'
  }

  const getFileDescription = (name: string) => {
    const descriptions: { [key: string]: string } = {
      'founder_education_framework.py': 'Framework for educating founders on constitutional AI principles',
      'ai_safety_pilot_generator.py': 'Automated generator for AI safety pilot programs',
      'anthropic_openai_paper_template.py': 'Research paper template for AI safety publications',
      'ethical_boundary_testing.py': 'Framework for testing ethical boundaries in AI systems',
      'README.md': 'Complete project overview and documentation',
      'constitution.md': 'Full constitutional framework for compute governance',
      'paper-template.md': 'Academic publication template with reproducible experiments',
      'customer_validation.db': 'Customer research and validation data',
      'ablation_study_report.md': 'Cost optimization ablation study results',
      'red_team_testing.py': 'Security and adversarial testing framework',
      'security_assessment_report.md': 'Comprehensive security assessment findings',
      'app.py': 'Main FastAPI dashboard application',
      'sdlc_analyzer.py': 'Software development lifecycle analysis tool',
      'Makefile': 'One-command operations for reproducible research',
    }
    return descriptions[name] || ''
  }

  const groupedFiles = files.reduce((acc, file) => {
    const category = file.path.split('/')[1] || 'root'
    if (!acc[category]) acc[category] = []
    acc[category].push(file)
    return acc
  }, {} as { [key: string]: FileItem[] })

  return (
    <div className="max-w-6xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-foreground mb-4">
          📁 Research Files & Documentation
        </h1>
        <p className="text-muted-foreground">
          Browse all research files, documentation, and implementation code for the Constitutional Compute Research Framework
        </p>
      </div>

      <div className="space-y-8">
        {Object.entries(groupedFiles).map(([category, categoryFiles]) => (
          <div key={category} className="bg-card rounded-lg border">
            <div className="border-b p-4">
              <h2 className="text-xl font-semibold flex items-center">
                {category === 'research' && '🔬 Research & Analysis'}
                {category === 'docs' && '📚 Documentation'}
                {category === 'eval' && '📊 Evaluation & Data'}
                {category === 'security' && '🔒 Security & Compliance'}
                {category === 'root' && '🛠️ Implementation & Config'}
                {!['research', 'docs', 'eval', 'security', 'root'].includes(category) && `📁 ${category}`}
              </h2>
            </div>
            <div className="divide-y">
              {categoryFiles.map((file) => (
                <div key={file.path} className="p-4 hover:bg-muted/50 transition-colors">
                  <div className="flex items-start space-x-3">
                    <span className="text-2xl flex-shrink-0">{getFileIcon(file)}</span>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center space-x-2">
                        <h3 className="font-medium text-foreground">{file.name}</h3>
                        {file.type === 'directory' && (
                          <span className="text-xs bg-blue-100 text-blue-800 px-2 py-1 rounded-full">
                            Directory
                          </span>
                        )}
                      </div>
                      {getFileDescription(file.name) && (
                        <p className="text-sm text-muted-foreground mt-1">
                          {getFileDescription(file.name)}
                        </p>
                      )}
                      <p className="text-xs text-muted-foreground mt-2 font-mono">
                        {file.path}
                      </p>
                    </div>
                    <div className="flex items-center space-x-2">
                      <button 
                        className="text-sm text-blue-600 hover:text-blue-800 font-medium"
                        onClick={() => {
                          // In a real implementation, this would open/download the file
                          alert(`This would open: ${file.path}\\n\\nTo access actual files, use:\\ncd /Users/brittanymurphy/Desktop/Butler/Projects/05_Constitutional_Compute_Research${file.path}`)
                        }}
                      >
                        View
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>

      <div className="mt-12 bg-blue-50 border border-blue-200 rounded-lg p-6">
        <h3 className="text-lg font-medium text-blue-900 mb-3">💡 How to Access Files</h3>
        <div className="text-sm text-blue-800">
          <p className="mb-2">All research files are located in:</p>
          <code className="bg-blue-100 px-2 py-1 rounded text-xs font-mono">
            /Users/brittanymurphy/Desktop/Butler/Projects/05_Constitutional_Compute_Research/
          </code>
          <p className="mt-3 mb-2">To view any file, you can:</p>
          <ul className="list-disc list-inside space-y-1">
            <li>Open Finder and navigate to the project folder</li>
            <li>Use VS Code or your preferred editor</li>
            <li>View through the terminal with <code className="bg-blue-100 px-1 rounded">cat filename</code></li>
          </ul>
        </div>
      </div>
    </div>
  )
}