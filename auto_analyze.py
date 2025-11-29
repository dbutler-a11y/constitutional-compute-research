#!/usr/bin/env python3
"""
Auto SDLC Analysis - Compact version for end-of-prompt analysis
"""

import subprocess
import sys
from pathlib import Path

def run_compact_analysis():
    """Run compact SDLC analysis suitable for end-of-prompt display"""
    try:
        # Change to the project directory
        project_dir = Path(__file__).parent
        
        # Import and run analyzer
        sys.path.append(str(project_dir))
        from sdlc_analyzer import SDLCAnalyzer
        
        analyzer = SDLCAnalyzer()
        analysis = analyzer.generate_overall_analysis()
        
        # Compact display format
        print("\n" + "="*80)
        print("📊 CONSTITUTIONAL COMPUTE FRAMEWORK - SDLC STATUS")
        print("="*80)
        print(f"🎯 **OVERALL SCORE**: {analysis['overall_score']}% - {analysis['status']}")
        print(f"🚀 **NEXT MILESTONE**: {analysis['next_milestone']}")
        print()
        print("📈 **SCORES BY DIMENSION**:")
        
        scores = analysis['scores']
        print(f"   🔬 Rigor: {scores['rigor']['score']}/5 ({scores['rigor']['weighted']:.0f}pts) - Experimental quality & baselines")
        print(f"   🔄 Reproducibility: {scores['reproducibility']['score']}/5 ({scores['reproducibility']['weighted']:.0f}pts) - One-command replication")
        print(f"   🛡️ Safety & Ethics: {scores['safety_ethics']['score']}/5 ({scores['safety_ethics']['weighted']:.0f}pts) - Constitutional governance")
        print(f"   🔧 Reliability: {scores['reliability']['score']}/5 ({scores['reliability']['weighted']:.0f}pts) - Uptime & error handling")
        print(f"   ⚡ Efficiency: {scores['efficiency']['score']}/5 ({scores['efficiency']['weighted']:.0f}pts) - Cost optimization")
        print(f"   📦 Delivery: {scores['delivery']['score']}/5 ({scores['delivery']['weighted']:.0f}pts) - Documentation & UX")
        print(f"   💰 Impact: {scores['impact']['score']}/5 ({scores['impact']['weighted']:.0f}pts) - Business readiness")
        
        if analysis['priority_actions']:
            print("\n🎯 **TOP 3 PRIORITY ACTIONS**:")
            for i, action in enumerate(analysis['priority_actions'][:3], 1):
                print(f"   {i}. {action}")
        
        print("\n💡 **IMPROVEMENT FOCUS**: " + (analysis['priority_actions'][0] if analysis['priority_actions'] else "Continue core development"))
        print("⚡ **RUN**: `make analyze` for detailed analysis and all recommendations")
        print("="*80)
        
        return analysis
        
    except Exception as e:
        print(f"\n⚠️ SDLC Analysis Error: {e}")
        print("📊 Run `python3 sdlc_analyzer.py` for detailed diagnostics")
        return None

if __name__ == "__main__":
    run_compact_analysis()