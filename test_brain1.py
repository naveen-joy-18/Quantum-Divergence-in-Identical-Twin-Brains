import json
import os
from datetime import datetime
from collections import Counter

class BrainMetricsTester:
    """
    Comprehensive testing and metrics generation for the Artificial Brain
    Generates detailed reports and SVG visualizations
    """
    
    def __init__(self, brain):
        self.brain = brain
        self.test_results = {}
        self.metrics = {}
        
    def test_memory_system(self):
        """Test memory capacity and retrieval"""
        print("\n=== TESTING MEMORY SYSTEM ===")
        
        results = {
            'short_term_capacity': len(self.brain.hippocampus['short_term_memory']),
            'short_term_max': self.brain.hippocampus['short_term_memory'].maxlen,
            'long_term_count': len(self.brain.hippocampus['long_term_memory']),
            'episodic_memories': len(self.brain.hippocampus['episodic_memory']),
            'spatial_locations': len(self.brain.hippocampus['spatial_memory']),
            'memory_efficiency': 0.0
        }
        
        # Calculate memory efficiency
        if results['short_term_max'] > 0:
            results['memory_efficiency'] = (results['short_term_capacity'] / results['short_term_max']) * 100
        
        # Test memory recall
        recall_test = []
        for memory in list(self.brain.hippocampus['long_term_memory'])[-5:]:
            recall_test.append({
                'content': memory.get('content', 'N/A'),
                'importance': memory.get('importance', 0),
                'emotion': memory.get('emotional_tag', 'neutral')
            })
        
        results['recent_memories_sample'] = recall_test
        
        print(f"✓ Short-term memory: {results['short_term_capacity']}/{results['short_term_max']}")
        print(f"✓ Long-term memories: {results['long_term_count']}")
        print(f"✓ Memory efficiency: {results['memory_efficiency']:.1f}%")
        
        self.test_results['memory_system'] = results
        return results
    
    def test_emotional_intelligence(self):
        """Test emotional processing and responses"""
        print("\n=== TESTING EMOTIONAL INTELLIGENCE ===")
        
        results = {
            'current_emotion': self.brain.amygdala['current_emotion'],
            'emotion_intensity': self.brain.amygdala['emotion_intensity'],
            'emotional_memories_count': len(self.brain.amygdala['emotional_memories']),
            'fear_responses': len(self.brain.amygdala['fear_responses']),
            'pleasure_responses': len(self.brain.amygdala['pleasure_responses']),
            'emotional_diversity': 0
        }
        
        # Calculate emotional diversity
        emotions = [em.get('emotion', 'neutral') for em in self.brain.amygdala['emotional_memories']]
        if emotions:
            unique_emotions = len(set(emotions))
            results['emotional_diversity'] = unique_emotions
            results['emotion_distribution'] = dict(Counter(emotions))
        
        # Emotional stability (variance in intensity)
        intensities = [em.get('intensity', 0) for em in self.brain.amygdala['emotional_memories']]
        if intensities:
            avg_intensity = sum(intensities) / len(intensities)
            results['average_emotional_intensity'] = round(avg_intensity, 2)
        
        print(f"✓ Current emotion: {results['current_emotion']}")
        print(f"✓ Emotional memories: {results['emotional_memories_count']}")
        print(f"✓ Emotional diversity: {results['emotional_diversity']} unique emotions")
        
        self.test_results['emotional_intelligence'] = results
        return results
    
    def test_cognitive_abilities(self):
        """Test thinking, decision making, and problem solving"""
        print("\n=== TESTING COGNITIVE ABILITIES ===")
        
        results = {
            'decisions_made': len(self.brain.cortex['frontal_lobe']['decision_making']),
            'problems_solved': len(self.brain.cortex['frontal_lobe']['problem_solving']),
            'active_thoughts': len(self.brain.consciousness['current_thoughts']),
            'awareness_level': self.brain.consciousness['awareness_level'],
            'working_memory_capacity': len(self.brain.prefrontal_cortex['working_memory']),
            'working_memory_max': self.brain.prefrontal_cortex['working_memory'].maxlen,
            'active_goals': len(self.brain.prefrontal_cortex['goals']),
            'impulse_control': self.brain.prefrontal_cortex['impulse_control'],
            'attention_focus': self.brain.prefrontal_cortex['attention_focus']
        }
        
        # Cognitive efficiency
        results['cognitive_efficiency'] = (
            results['awareness_level'] * 0.4 +
            results['impulse_control'] * 0.3 +
            (results['working_memory_capacity'] / results['working_memory_max']) * 0.3
        ) * 100
        
        print(f"✓ Decisions made: {results['decisions_made']}")
        print(f"✓ Problems solved: {results['problems_solved']}")
        print(f"✓ Awareness level: {results['awareness_level']:.2f}")
        print(f"✓ Cognitive efficiency: {results['cognitive_efficiency']:.1f}%")
        
        self.test_results['cognitive_abilities'] = results
        return results
    
    def test_skill_proficiency(self):
        """Test learned skills and their mastery levels"""
        print("\n=== TESTING SKILL PROFICIENCY ===")
        
        skills = self.brain.cerebellum['motor_skills']
        results = {
            'total_skills': len(skills),
            'skills_detail': {},
            'average_proficiency': 0.0,
            'mastered_skills': 0,
            'learning_skills': 0
        }
        
        total_proficiency = 0
        for skill_name, skill_data in skills.items():
            proficiency = skill_data['proficiency']
            total_proficiency += proficiency
            
            results['skills_detail'][skill_name] = {
                'proficiency': round(proficiency, 2),
                'practice_sessions': skill_data['practice_sessions'],
                'status': 'mastered' if proficiency > 0.8 else 'learning'
            }
            
            if proficiency > 0.8:
                results['mastered_skills'] += 1
            else:
                results['learning_skills'] += 1
        
        if skills:
            results['average_proficiency'] = round(total_proficiency / len(skills), 2)
        
        print(f"✓ Total skills: {results['total_skills']}")
        print(f"✓ Average proficiency: {results['average_proficiency']:.2f}")
        print(f"✓ Mastered skills: {results['mastered_skills']}")
        
        self.test_results['skill_proficiency'] = results
        return results
    
    def test_habit_formation(self):
        """Test habits and behavioral patterns"""
        print("\n=== TESTING HABIT FORMATION ===")
        
        habits = self.brain.basal_ganglia['habits']
        results = {
            'total_habits': len(habits),
            'habits_detail': [],
            'strong_habits': 0,
            'weak_habits': 0,
            'average_habit_strength': 0.0,
            'total_repetitions': 0
        }
        
        total_strength = 0
        total_reps = 0
        
        for habit in habits:
            strength = habit.get('strength', 0)
            reps = habit.get('repetitions', 0)
            total_strength += strength
            total_reps += reps
            
            results['habits_detail'].append({
                'action': habit.get('action', 'unknown'),
                'strength': round(strength, 2),
                'repetitions': reps,
                'reward': habit.get('reward', 0)
            })
            
            if strength > 0.7:
                results['strong_habits'] += 1
            else:
                results['weak_habits'] += 1
        
        if habits:
            results['average_habit_strength'] = round(total_strength / len(habits), 2)
            results['total_repetitions'] = total_reps
        
        print(f"✓ Total habits: {results['total_habits']}")
        print(f"✓ Strong habits: {results['strong_habits']}")
        print(f"✓ Average strength: {results['average_habit_strength']:.2f}")
        
        self.test_results['habit_formation'] = results
        return results
    
    def test_neurotransmitter_balance(self):
        """Test neurotransmitter levels and balance"""
        print("\n=== TESTING NEUROTRANSMITTER BALANCE ===")
        
        nt = self.brain.neurotransmitters
        results = {
            'levels': dict(nt),
            'balance_score': 0.0,
            'optimal_range': [0.4, 0.6],
            'imbalanced': []
        }
        
        # Check balance
        total_deviation = 0
        for name, level in nt.items():
            if level < 0.4 or level > 0.6:
                results['imbalanced'].append(name)
            deviation = abs(0.5 - level)
            total_deviation += deviation
        
        results['balance_score'] = max(0, 100 - (total_deviation * 100))
        
        print(f"✓ Balance score: {results['balance_score']:.1f}%")
        print(f"✓ Dopamine: {nt['dopamine']:.2f}")
        print(f"✓ Serotonin: {nt['serotonin']:.2f}")
        
        self.test_results['neurotransmitter_balance'] = results
        return results
    
    def test_homeostasis(self):
        """Test internal balance and drives"""
        print("\n=== TESTING HOMEOSTASIS ===")
        
        hypo = self.brain.hypothalamus
        results = {
            'hunger': hypo['hunger'],
            'thirst': hypo['thirst'],
            'sleep_drive': hypo['sleep_drive'],
            'temperature': hypo['temperature_regulation'],
            'circadian_rhythm': hypo['circadian_rhythm'],
            'homeostasis_score': 0.0,
            'needs_attention': []
        }
        
        # Check what needs attention
        if hypo['hunger'] > 0.7:
            results['needs_attention'].append('hunger')
        if hypo['thirst'] > 0.7:
            results['needs_attention'].append('thirst')
        if hypo['sleep_drive'] > 0.8:
            results['needs_attention'].append('sleep')
        
        # Calculate homeostasis score
        balance = (
            (1 - hypo['hunger']) * 0.33 +
            (1 - hypo['thirst']) * 0.33 +
            (1 - hypo['sleep_drive']) * 0.34
        ) * 100
        results['homeostasis_score'] = round(balance, 1)
        
        print(f"✓ Homeostasis score: {results['homeostasis_score']:.1f}%")
        print(f"✓ Hunger: {results['hunger']:.2f}")
        print(f"✓ Needs attention: {results['needs_attention']}")
        
        self.test_results['homeostasis'] = results
        return results
    
    def test_personality_traits(self):
        """Test personality characteristics"""
        print("\n=== TESTING PERSONALITY TRAITS ===")
        
        traits = self.brain.cortex['frontal_lobe']['personality_traits']
        results = {
            'traits': dict(traits),
            'trait_count': len(traits),
            'average_trait_value': 0.0,
            'dominant_traits': [],
            'developing_traits': []
        }
        
        if traits:
            avg = sum(traits.values()) / len(traits)
            results['average_trait_value'] = round(avg, 2)
            
            for trait, value in traits.items():
                if value > 0.75:
                    results['dominant_traits'].append(trait)
                elif value < 0.5:
                    results['developing_traits'].append(trait)
        
        print(f"✓ Personality traits: {results['trait_count']}")
        print(f"✓ Average trait value: {results['average_trait_value']:.2f}")
        print(f"✓ Dominant traits: {results['dominant_traits']}")
        
        self.test_results['personality_traits'] = results
        return results
    
    def test_sensory_processing(self):
        """Test sensory input processing"""
        print("\n=== TESTING SENSORY PROCESSING ===")
        
        results = {
            'visual_inputs': len(self.brain.cortex['occipital_lobe']['visual_processing']),
            'auditory_inputs': len(self.brain.cortex['temporal_lobe']['auditory_processing']),
            'sensory_buffer': len(self.brain.thalamus['sensory_input_buffer']),
            'buffer_capacity': self.brain.thalamus['sensory_input_buffer'].maxlen,
            'language_comprehension': len(self.brain.cortex['temporal_lobe']['language_comprehension']),
            'spatial_awareness': len(self.brain.cortex['parietal_lobe']['spatial_awareness'])
        }
        
        results['sensory_integration_score'] = (
            (results['visual_inputs'] + results['auditory_inputs']) / 
            max(1, results['buffer_capacity'])
        ) * 50
        
        print(f"✓ Visual inputs: {results['visual_inputs']}")
        print(f"✓ Auditory inputs: {results['auditory_inputs']}")
        print(f"✓ Language items: {results['language_comprehension']}")
        
        self.test_results['sensory_processing'] = results
        return results
    
    def calculate_overall_metrics(self):
        """Calculate overall brain health and performance metrics"""
        print("\n=== CALCULATING OVERALL METRICS ===")
        
        self.metrics = {
            'brain_id': self.brain.brain_id,
            'test_date': datetime.now().isoformat(),
            'age_in_cycles': self.brain.age_in_cycles,
            'overall_health': 0.0,
            'performance_scores': {},
            'recommendations': []
        }
        
        # Calculate individual scores
        scores = {}
        
        if 'memory_system' in self.test_results:
            mem = self.test_results['memory_system']
            scores['memory'] = (mem['memory_efficiency'] + 
                               min(100, mem['long_term_count'] * 2)) / 2
        
        if 'cognitive_abilities' in self.test_results:
            cog = self.test_results['cognitive_abilities']
            scores['cognition'] = cog['cognitive_efficiency']
        
        if 'emotional_intelligence' in self.test_results:
            emo = self.test_results['emotional_intelligence']
            scores['emotional'] = min(100, emo['emotional_memories_count'] * 10)
        
        if 'skill_proficiency' in self.test_results:
            skill = self.test_results['skill_proficiency']
            scores['skills'] = skill['average_proficiency'] * 100
        
        if 'neurotransmitter_balance' in self.test_results:
            nt = self.test_results['neurotransmitter_balance']
            scores['neurochemical'] = nt['balance_score']
        
        if 'homeostasis' in self.test_results:
            homo = self.test_results['homeostasis']
            scores['homeostasis'] = homo['homeostasis_score']
        
        self.metrics['performance_scores'] = scores
        
        # Calculate overall health
        if scores:
            self.metrics['overall_health'] = round(sum(scores.values()) / len(scores), 1)
        
        # Generate recommendations
        if scores.get('memory', 0) < 60:
            self.metrics['recommendations'].append("Increase memory formation activities")
        if scores.get('skills', 0) < 50:
            self.metrics['recommendations'].append("Practice skills more frequently")
        if scores.get('emotional', 0) < 40:
            self.metrics['recommendations'].append("Develop emotional intelligence")
        if scores.get('homeostasis', 0) < 70:
            self.metrics['recommendations'].append("Address basic needs (hunger, sleep)")
        
        print(f"✓ Overall health: {self.metrics['overall_health']:.1f}%")
        print(f"✓ Performance scores calculated")
        
        return self.metrics
    
    def generate_svg_visualization(self, filename=None):
        """Generate SVG visualization of brain metrics"""
        if not filename:
            filename = f"{self.brain.brain_id}_metrics_visualization.svg"
        
        print(f"\n=== GENERATING SVG VISUALIZATION ===")
        
        scores = self.metrics.get('performance_scores', {})
        overall = self.metrics.get('overall_health', 0)
        
        # SVG dimensions
        width = 1200
        height = 800
        
        svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
    <!-- Background -->
    <rect width="{width}" height="{height}" fill="#f8f9fa"/>
    
    <!-- Title -->
    <text x="600" y="40" font-family="Arial, sans-serif" font-size="28" font-weight="bold" text-anchor="middle" fill="#2c3e50">
        Brain Metrics Dashboard
    </text>
    <text x="600" y="70" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#7f8c8d">
        Brain ID: {self.brain.brain_id} | Age: {self.brain.age_in_cycles} cycles | Overall Health: {overall:.1f}%
    </text>
    
    <!-- Overall Health Circle -->
    <circle cx="600" cy="200" r="80" fill="none" stroke="#e0e0e0" stroke-width="15"/>
    <circle cx="600" cy="200" r="80" fill="none" stroke="{self._get_health_color(overall)}" stroke-width="15"
            stroke-dasharray="{2 * 3.14159 * 80 * overall / 100} {2 * 3.14159 * 80}"
            transform="rotate(-90 600 200)"/>
    <text x="600" y="200" font-family="Arial, sans-serif" font-size="32" font-weight="bold" text-anchor="middle" fill="#2c3e50">
        {overall:.1f}%
    </text>
    <text x="600" y="225" font-family="Arial, sans-serif" font-size="14" text-anchor="middle" fill="#7f8c8d">
        Overall Health
    </text>
'''
        
        # Performance Bars
        bar_y = 320
        bar_height = 40
        bar_spacing = 60
        bar_width = 500
        
        svg += '    <!-- Performance Metrics -->\n'
        svg += '    <text x="100" y="300" font-family="Arial, sans-serif" font-size="20" font-weight="bold" fill="#2c3e50">Performance Scores</text>\n'
        
        for i, (category, score) in enumerate(scores.items()):
            y = bar_y + i * bar_spacing
            bar_fill_width = (score / 100) * bar_width
            color = self._get_score_color(score)
            
            svg += f'''
    <!-- {category.capitalize()} -->
    <rect x="100" y="{y}" width="{bar_width}" height="{bar_height}" fill="#e0e0e0" rx="5"/>
    <rect x="100" y="{y}" width="{bar_fill_width}" height="{bar_height}" fill="{color}" rx="5"/>
    <text x="110" y="{y + 25}" font-family="Arial, sans-serif" font-size="14" fill="#2c3e50" font-weight="bold">
        {category.upper()}
    </text>
    <text x="{600 - 10}" y="{y + 25}" font-family="Arial, sans-serif" font-size="14" fill="#2c3e50" text-anchor="end">
        {score:.1f}%
    </text>
'''
        
        # Neurotransmitter Levels
        if 'neurotransmitter_balance' in self.test_results:
            nt_levels = self.test_results['neurotransmitter_balance']['levels']
            
            svg += '''
    <!-- Neurotransmitter Levels -->
    <text x="700" y="320" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#2c3e50">Neurotransmitters</text>
'''
            
            nt_y = 350
            nt_names = list(nt_levels.keys())
            for i, (nt_name, level) in enumerate(nt_levels.items()):
                y = nt_y + i * 40
                bar_w = level * 300
                
                svg += f'''
    <text x="710" y="{y + 15}" font-family="Arial, sans-serif" font-size="12" fill="#555">{nt_name[:8]}</text>
    <rect x="850" y="{y}" width="300" height="20" fill="#e0e0e0" rx="3"/>
    <rect x="850" y="{y}" width="{bar_w}" height="20" fill="#3498db" rx="3"/>
    <text x="860" y="{y + 15}" font-family="Arial, sans-serif" font-size="11" fill="white">{level:.2f}</text>
'''
        
        # Recommendations Box
        recommendations = self.metrics.get('recommendations', [])
        if recommendations:
            svg += '''
    <!-- Recommendations -->
    <rect x="700" y="600" width="450" height="150" fill="#fff3cd" stroke="#ffc107" stroke-width="2" rx="10"/>
    <text x="720" y="630" font-family="Arial, sans-serif" font-size="16" font-weight="bold" fill="#856404">
        💡 Recommendations
    </text>
'''
            for i, rec in enumerate(recommendations[:3]):
                svg += f'''
    <text x="720" y="{655 + i * 25}" font-family="Arial, sans-serif" font-size="13" fill="#856404">
        • {rec}
    </text>
'''
        
        # Footer
        svg += f'''
    <!-- Footer -->
    <text x="600" y="780" font-family="Arial, sans-serif" font-size="12" text-anchor="middle" fill="#95a5a6">
        Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    </text>
</svg>'''
        
        # Save SVG
        with open(filename, 'w') as f:
            f.write(svg)
        
        print(f"✓ SVG visualization saved: {filename}")
        return filename
    
    def _get_health_color(self, score):
        """Get color based on health score"""
        if score >= 80:
            return "#27ae60"  # Green
        elif score >= 60:
            return "#f39c12"  # Orange
        elif score >= 40:
            return "#e67e22"  # Dark orange
        else:
            return "#e74c3c"  # Red
    
    def _get_score_color(self, score):
        """Get color based on score"""
        if score >= 75:
            return "#2ecc71"  # Green
        elif score >= 50:
            return "#3498db"  # Blue
        elif score >= 25:
            return "#f39c12"  # Orange
        else:
            return "#e74c3c"  # Red
    
    def generate_text_report(self, filename=None):
        """Generate comprehensive text report"""
        if not filename:
            filename = f"{self.brain.brain_id}_metrics_report.txt"
        
        print(f"\n=== GENERATING TEXT REPORT ===")
        
        report = []
        report.append("=" * 80)
        report.append("ARTIFICIAL BRAIN METRICS REPORT")
        report.append("=" * 80)
        report.append(f"\nBrain ID: {self.brain.brain_id}")
        report.append(f"Test Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Brain Age: {self.brain.age_in_cycles} cycles")
        report.append(f"Overall Health Score: {self.metrics.get('overall_health', 0):.1f}%")
        report.append("\n" + "=" * 80)
        
        # Detailed test results
        for test_name, results in self.test_results.items():
            report.append(f"\n{test_name.upper().replace('_', ' ')}")
            report.append("-" * 80)
            self._format_dict(results, report, indent=2)
        
        # Performance Scores
        report.append("\n\nPERFORMANCE SCORES")
        report.append("-" * 80)
        for category, score in self.metrics.get('performance_scores', {}).items():
            report.append(f"  {category.capitalize():<20} {score:>6.1f}%  {'█' * int(score/5)}")
        
        # Recommendations
        recommendations = self.metrics.get('recommendations', [])
        if recommendations:
            report.append("\n\nRECOMMENDATIONS")
            report.append("-" * 80)
            for i, rec in enumerate(recommendations, 1):
                report.append(f"  {i}. {rec}")
        
        report.append("\n" + "=" * 80)
        report.append("END OF REPORT")
        report.append("=" * 80)
        
        # Save report
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report))
        
        print(f"✓ Text report saved: {filename}")
        return filename
    
    def _format_dict(self, data, report, indent=0):
        """Helper to format dictionary for text report"""
        prefix = "  " * indent
        for key, value in data.items():
            if isinstance(value, dict):
                report.append(f"{prefix}{key}:")
                self._format_dict(value, report, indent + 1)
            elif isinstance(value, list) and value and isinstance(value[0], dict):
                report.append(f"{prefix}{key}:")
                for item in value[:3]:  # Show first 3 items
                    self._format_dict(item, report, indent + 1)
                if len(value) > 3:
                    report.append(f"{prefix}  ... and {len(value) - 3} more")
            else:
                report.append(f"{prefix}{key}: {value}")
    
    def generate_json_report(self, filename=None):
        """Generate JSON report with all metrics"""
        if not filename:
            filename = f"{self.brain.brain_id}_metrics_report.json"
        
        print(f"\n=== GENERATING JSON REPORT ===")
        
        full_report = {
            'metadata': {
                'brain_id': self.brain.brain_id,
                'test_date': datetime.now().isoformat(),
                'age_in_cycles': self.brain.age_in_cycles
            },
            'overall_metrics': self.metrics,
            'detailed_tests': self.test_results,
            'brain_state': self.brain.get_brain_state()
        }
        
        with open(filename, 'w') as f:
            json.dump(full_report, f, indent=2, default=str)
        
        print(f"✓ JSON report saved: {filename}")
        return filename
    
    def run_full_diagnostic(self):
        """Run complete diagnostic suite"""
        print("\n" + "=" * 80)
        print("STARTING COMPREHENSIVE BRAIN DIAGNOSTIC")
        print("=" * 80)
        
        # Run all tests
        self.test_memory_system()
        self.test_emotional_intelligence()
        self.test_cognitive_abilities()
        self.test_skill_proficiency()
        self.test_habit_formation()
        self.test_neurotransmitter_balance()
        self.test_homeostasis()
        self.test_personality_traits()
        self.test_sensory_processing()
        
        # Calculate metrics
        self.calculate_overall_metrics()
        
        # Generate reports
        svg_file = self.generate_svg_visualization()
        text_file = self.generate_text_report()
        json_file = self.generate_json_report()
        
        print("\n" + "=" * 80)
        print("DIAGNOSTIC COMPLETE")
        print("=" * 80)
        print(f"\n📊 Overall Health: {self.metrics['overall_health']:.1f}%")
        print(f"\n📁 Generated Files:")
        print(f"   • {svg_file} (Visual Dashboard)")
        print(f"   • {text_file} (Detailed Report)")
        print(f"   • {json_file} (Raw Data)")
        print("\n" + "=" * 80)
        
        return {
            'svg': svg_file,
            'text': text_file,
            'json': json_file,
            'metrics': self.metrics
        }


# USAGE
if __name__ == "__main__":
    import sys
    import os
    
    # Add current directory to path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    try:
        from brain_1 import ArtificialBrain
    except ImportError:
        import importlib.util
        spec = importlib.util.spec_from_file_location("brain_1", 
                                                       os.path.join(os.path.dirname(__file__), "brain_1.py"))
        if spec and spec.loader:
            artificial_brain = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(artificial_brain)
            ArtificialBrain = artificial_brain.ArtificialBrain
        else:
            print("ERROR: Cannot find artificial_brain.py")
            sys.exit(1)
    
    # Load existing brain or create new one
    print("Loading brain...")
    brain = ArtificialBrain.load_from_file("brain_1")
    
    # Create tester
    tester = BrainMetricsTester(brain)
    
    # Run full diagnostic
    results = tester.run_full_diagnostic()
    
    # Print summary
    print("\n" + "🧠" * 40)
    print("\nKEY METRICS SUMMARY:")
    print("-" * 80)
    
    for category, score in results['metrics']['performance_scores'].items():
        bar = "█" * int(score / 5) + "░" * (20 - int(score / 5))
        print(f"{category.capitalize():<20} [{bar}] {score:.1f}%")
    
    print("\n" + "🧠" * 40)
    
    # Show recommendations
    if results['metrics']['recommendations']:
        print("\n💡 RECOMMENDATIONS:")
        for i, rec in enumerate(results['metrics']['recommendations'], 1):
            print(f"   {i}. {rec}")
    
    print(f"\n✅ All reports generated successfully!")
    print(f"   Open '{results['svg']}' to view the visual dashboard")