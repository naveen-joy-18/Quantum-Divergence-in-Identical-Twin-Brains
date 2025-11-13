import os
import pickle
import json
from datetime import datetime

class BrainFinder:
    """
    Automatically find and identify all brain files in the current directory
    """
    
    def __init__(self):
        self.brains = []
        
    def find_all_brains(self):
        """Find all brain state files in current directory"""
        print("\n" + "🔍" * 50)
        print("SEARCHING FOR BRAIN FILES...")
        print("🔍" * 50)
        
        # Look for .pkl files
        pkl_files = [f for f in os.listdir('.') if f.endswith('_state.pkl')]
        
        if not pkl_files:
            print("\n❌ No brain files found in current directory!")
            print("   Looking for files ending with '_state.pkl'")
            return []
        
        print(f"\n✓ Found {len(pkl_files)} brain file(s)!")
        
        for pkl_file in pkl_files:
            brain_id = pkl_file.replace('_state.pkl', '')
            self.brains.append({
                'id': brain_id,
                'pkl_file': pkl_file,
                'json_file': f"{brain_id}_summary.json"
            })
        
        return self.brains
    
    def analyze_brain(self, brain_id, pkl_file):
        """Analyze a brain to determine if it's trained or blank"""
        print(f"\n📊 Analyzing: {brain_id}")
        print("-" * 80)
        
        try:
            # Load brain state
            with open(pkl_file, 'rb') as f:
                brain_data = pickle.load(f)
            
            # Analyze components
            analysis = {
                'brain_id': brain_id,
                'is_trained': False,
                'is_blank': False,
                'score': 0,
                'details': {}
            }
            
            # Check memories
            ltm_count = len(brain_data.get('hippocampus', {}).get('long_term_memory', []))
            stm_count = len(brain_data.get('hippocampus', {}).get('short_term_memory', []))
            total_memories = ltm_count + stm_count
            
            analysis['details']['total_memories'] = total_memories
            analysis['details']['long_term_memories'] = ltm_count
            analysis['details']['short_term_memories'] = stm_count
            
            # Check skills
            skills = brain_data.get('cerebellum', {}).get('motor_skills', {})
            skill_count = len(skills)
            
            analysis['details']['skills_learned'] = skill_count
            analysis['details']['skill_names'] = list(skills.keys())
            
            # Check habits
            habits = brain_data.get('basal_ganglia', {}).get('habits', [])
            habit_count = len(habits)
            
            analysis['details']['habits_formed'] = habit_count
            
            # Check personality traits
            traits = brain_data.get('cortex', {}).get('frontal_lobe', {}).get('personality_traits', {})
            trait_count = len(traits)
            
            analysis['details']['personality_traits'] = trait_count
            
            # Check emotional memories
            em_count = len(brain_data.get('amygdala', {}).get('emotional_memories', []))
            
            analysis['details']['emotional_memories'] = em_count
            
            # Check language
            lang_count = len(brain_data.get('cortex', {}).get('temporal_lobe', {}).get('language_comprehension', []))
            
            analysis['details']['language_items'] = lang_count
            
            # Check decisions and problems
            decisions = len(brain_data.get('cortex', {}).get('frontal_lobe', {}).get('decision_making', []))
            problems = len(brain_data.get('cortex', {}).get('frontal_lobe', {}).get('problem_solving', []))
            
            analysis['details']['decisions_made'] = decisions
            analysis['details']['problems_solved'] = problems
            
            # Check consciousness
            awareness = brain_data.get('consciousness', {}).get('awareness_level', 0)
            self_aware = brain_data.get('consciousness', {}).get('self_awareness', False)
            
            analysis['details']['awareness_level'] = awareness
            analysis['details']['self_awareness'] = self_aware
            
            # Check age
            age = brain_data.get('age_in_cycles', 0)
            experiences = brain_data.get('total_experiences', 0)
            
            analysis['details']['age_cycles'] = age
            analysis['details']['total_experiences'] = experiences
            
            # Calculate training score
            score = 0
            score += min(total_memories, 50)  # Up to 50 points for memories
            score += min(skill_count * 10, 20)  # Up to 20 points for skills
            score += min(habit_count * 5, 10)  # Up to 10 points for habits
            score += min(trait_count * 2, 5)  # Up to 5 points for traits
            score += min(lang_count * 2, 10)  # Up to 10 points for language
            score += min(decisions + problems, 5)  # Up to 5 points
            
            analysis['score'] = score
            
            # Determine if trained or blank
            if score > 20:
                analysis['is_trained'] = True
                analysis['category'] = "TRAINED BRAIN"
            elif score > 0:
                analysis['is_trained'] = True
                analysis['category'] = "PARTIALLY TRAINED"
            else:
                analysis['is_blank'] = True
                analysis['category'] = "BLANK BRAIN"
            
            # Display results
            print(f"  Category: {analysis['category']}")
            print(f"  Training Score: {score}/100")
            print(f"\n  📈 Statistics:")
            print(f"     • Memories: {total_memories}")
            print(f"     • Skills: {skill_count}")
            print(f"     • Habits: {habit_count}")
            print(f"     • Personality Traits: {trait_count}")
            print(f"     • Language Items: {lang_count}")
            print(f"     • Emotional Memories: {em_count}")
            print(f"     • Decisions Made: {decisions}")
            print(f"     • Problems Solved: {problems}")
            print(f"     • Age: {age} cycles")
            print(f"     • Experiences: {experiences}")
            print(f"     • Awareness Level: {awareness:.2f}")
            print(f"     • Self Awareness: {self_aware}")
            
            return analysis
            
        except Exception as e:
            print(f"  ❌ Error analyzing brain: {e}")
            return None
    
    def generate_report(self):
        """Generate a comprehensive report of all brains"""
        print("\n" + "=" * 80)
        print("BRAIN IDENTIFICATION REPORT")
        print("=" * 80)
        
        if not self.brains:
            print("\n❌ No brains found!")
            return
        
        analyses = []
        
        for brain in self.brains:
            analysis = self.analyze_brain(brain['id'], brain['pkl_file'])
            if analysis:
                analyses.append(analysis)
        
        # Categorize brains
        trained_brains = [a for a in analyses if a['is_trained']]
        blank_brains = [a for a in analyses if a['is_blank']]
        
        print("\n" + "=" * 80)
        print("SUMMARY")
        print("=" * 80)
        
        print(f"\n📊 Total Brains Found: {len(analyses)}")
        print(f"   • Trained/Partially Trained: {len(trained_brains)}")
        print(f"   • Blank: {len(blank_brains)}")
        
        if trained_brains:
            print("\n" + "-" * 80)
            print("🧠 TRAINED BRAINS (Sorted by training score):")
            print("-" * 80)
            
            # Sort by score
            trained_brains.sort(key=lambda x: x['score'], reverse=True)
            
            for i, brain in enumerate(trained_brains, 1):
                print(f"\n  {i}. Brain ID: '{brain['brain_id']}'")
                print(f"     Category: {brain['category']}")
                print(f"     Training Score: {brain['score']}/100")
                print(f"     Memories: {brain['details']['total_memories']}")
                print(f"     Skills: {brain['details']['skills_learned']}")
                print(f"     Habits: {brain['details']['habits_formed']}")
        
        if blank_brains:
            print("\n" + "-" * 80)
            print("📄 BLANK BRAINS:")
            print("-" * 80)
            
            for i, brain in enumerate(blank_brains, 1):
                print(f"\n  {i}. Brain ID: '{brain['brain_id']}'")
                print(f"     Category: {brain['category']}")
                print(f"     All components empty or at defaults")
        
        # Recommendations
        print("\n" + "=" * 80)
        print("💡 RECOMMENDATIONS FOR QUANTUM ENTANGLEMENT")
        print("=" * 80)
        
        if trained_brains and blank_brains:
            best_source = trained_brains[0]
            best_target = blank_brains[0]
            
            print(f"\n✅ Recommended Configuration:")
            print(f"   SOURCE Brain: '{best_source['brain_id']}'  (Most trained)")
            print(f"   TARGET Brain: '{best_target['brain_id']}'  (Blank)")
            
            print(f"\n📝 Command to run:")
            print(f"   python quantum_brain_entanglement.py")
            print(f"   Then enter:")
            print(f"      Source: {best_source['brain_id']}")
            print(f"      Target: {best_target['brain_id']}")
            
        elif trained_brains and not blank_brains:
            print(f"\n⚠️  You have trained brains but no blank brain!")
            print(f"   Create a blank brain first:")
            print(f"      python create_blank_brain.py")
            
        elif blank_brains and not trained_brains:
            print(f"\n⚠️  You only have blank brains!")
            print(f"   Train a brain first:")
            print(f"      python train_brain1.py")
            
        else:
            print(f"\n⚠️  No brains found in current directory!")
        
        print("\n" + "=" * 80)
        
        # Save report to file
        report_data = {
            'scan_date': datetime.now().isoformat(),
            'total_brains': len(analyses),
            'trained_brains': [{'id': b['brain_id'], 'score': b['score'], 'details': b['details']} for b in trained_brains],
            'blank_brains': [{'id': b['brain_id'], 'details': b['details']} for b in blank_brains],
            'all_analyses': analyses
        }
        
        report_file = "brain_identification_report.json"
        with open(report_file, 'w') as f:
            json.dump(report_data, f, indent=2, default=str)
        
        print(f"\n📄 Detailed report saved to: {report_file}")
        
        return {
            'trained': trained_brains,
            'blank': blank_brains,
            'all': analyses
        }


# MAIN PROGRAM
if __name__ == "__main__":
    print("\n" + "🧠" * 50)
    print("\nAUTOMATIC BRAIN IDENTIFIER")
    print("Find and categorize all brain files")
    print("\n" + "🧠" * 50)
    
    finder = BrainFinder()
    
    # Find all brains
    brains = finder.find_all_brains()
    
    if brains:
        # Analyze and generate report
        results = finder.generate_report()
        
        # Interactive selection
        if results['trained'] and results['blank']:
            print("\n" + "=" * 80)
            print("🚀 QUICK ENTANGLEMENT SETUP")
            print("=" * 80)
            
            response = input("\nWould you like to see the recommended entanglement command? (yes/no): ").strip().lower()
            
            if response in ['yes', 'y']:
                best_source = results['trained'][0]['brain_id']
                best_target = results['blank'][0]['brain_id']
                
                print(f"\n✨ Copy and paste this command:")
                print(f"\n   python quantum_brain_entanglement.py")
                print(f"\n   When prompted, enter:")
                print(f"   SOURCE: {best_source}")
                print(f"   TARGET: {best_target}")
                
                print(f"\n   Or run comparison after entanglement:")
                print(f"   python brain_comparison_metrics.py")
                print(f"   FIRST: {best_source}")
                print(f"   SECOND: {best_target}")
    else:
        print("\n💡 TIP: Create brains using:")
        print("   • python artificial_brain.py  (for trained brain)")
        print("   • python create_blank_brain.py  (for blank brain)")
    
    print("\n" + "🧠" * 50 + "\n")