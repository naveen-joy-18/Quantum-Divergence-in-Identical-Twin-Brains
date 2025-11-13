import json
import numpy as np
from datetime import datetime
import sys
import os
from collections import Counter

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from brain_1 import ArtificialBrain
except ImportError:
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("artificial_brain", 
                                                       os.path.join(os.path.dirname(__file__), "artificial_brain.py"))
        if spec and spec.loader:
            artificial_brain = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(artificial_brain)
            ArtificialBrain = artificial_brain.ArtificialBrain
    except:
        pass

try:
    from brain_2 import BlankArtificialBrain
except ImportError:
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("create_blank_brain", 
                                                       os.path.join(os.path.dirname(__file__), "create_blank_brain.py"))
        if spec and spec.loader:
            create_blank_brain = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(create_blank_brain)
            BlankArtificialBrain = create_blank_brain.BlankArtificialBrain
    except:
        pass


class BrainComparisonMetrics:
    """
    Advanced brain comparison system with accuracy, similarity, and AUC metrics
    """
    
    def __init__(self, brain1, brain2):
        self.brain1 = brain1
        self.brain2 = brain2
        self.metrics = {}
        self.component_scores = {}
        
    def calculate_memory_similarity(self):
        """Calculate memory system similarity between two brains"""
        print("\n" + "=" * 80)
        print("ANALYZING MEMORY SYSTEMS")
        print("=" * 80)
        
        metrics = {
            'component': 'Memory System',
            'sub_metrics': {}
        }
        
        # Short-term memory comparison
        stm1 = list(self.brain1.hippocampus['short_term_memory'])
        stm2 = list(self.brain2.hippocampus['short_term_memory'])
        
        stm_count_match = len(stm1) == len(stm2)
        stm_accuracy = 100.0 if stm_count_match else (min(len(stm1), len(stm2)) / max(len(stm1), len(stm2)) * 100) if max(len(stm1), len(stm2)) > 0 else 0
        
        metrics['sub_metrics']['short_term_memory'] = {
            'brain1_count': len(stm1),
            'brain2_count': len(stm2),
            'accuracy': round(stm_accuracy, 2),
            'perfect_match': stm_count_match
        }
        
        # Long-term memory comparison
        ltm1 = self.brain1.hippocampus['long_term_memory']
        ltm2 = self.brain2.hippocampus['long_term_memory']
        
        ltm_count_match = len(ltm1) == len(ltm2)
        ltm_accuracy = 100.0 if ltm_count_match else (min(len(ltm1), len(ltm2)) / max(len(ltm1), len(ltm2)) * 100) if max(len(ltm1), len(ltm2)) > 0 else 0
        
        # Content similarity
        ltm_content_similarity = self._calculate_content_similarity(ltm1, ltm2)
        
        metrics['sub_metrics']['long_term_memory'] = {
            'brain1_count': len(ltm1),
            'brain2_count': len(ltm2),
            'count_accuracy': round(ltm_accuracy, 2),
            'content_similarity': round(ltm_content_similarity, 2),
            'perfect_match': ltm_count_match
        }
        
        # Episodic memory comparison
        em1 = self.brain1.hippocampus['episodic_memory']
        em2 = self.brain2.hippocampus['episodic_memory']
        
        em_accuracy = 100.0 if len(em1) == len(em2) else (min(len(em1), len(em2)) / max(len(em1), len(em2)) * 100) if max(len(em1), len(em2)) > 0 else 0
        
        metrics['sub_metrics']['episodic_memory'] = {
            'brain1_count': len(em1),
            'brain2_count': len(em2),
            'accuracy': round(em_accuracy, 2),
            'perfect_match': len(em1) == len(em2)
        }
        
        # Spatial memory comparison
        sm1 = self.brain1.hippocampus['spatial_memory']
        sm2 = self.brain2.hippocampus['spatial_memory']
        
        sm_keys_match = set(sm1.keys()) == set(sm2.keys())
        sm_accuracy = 100.0 if sm_keys_match else (len(set(sm1.keys()) & set(sm2.keys())) / len(set(sm1.keys()) | set(sm2.keys())) * 100) if len(set(sm1.keys()) | set(sm2.keys())) > 0 else 0
        
        metrics['sub_metrics']['spatial_memory'] = {
            'brain1_locations': len(sm1),
            'brain2_locations': len(sm2),
            'accuracy': round(sm_accuracy, 2),
            'perfect_match': sm_keys_match
        }
        
        # Overall memory similarity
        all_accuracies = [stm_accuracy, ltm_accuracy, ltm_content_similarity, em_accuracy, sm_accuracy]
        overall_similarity = sum(all_accuracies) / len(all_accuracies)
        
        metrics['overall_similarity'] = round(overall_similarity, 2)
        metrics['perfect_match'] = all(m.get('perfect_match', False) for m in metrics['sub_metrics'].values())
        
        print(f"\n📊 Memory System Similarity: {overall_similarity:.2f}%")
        print(f"   Short-term: {stm_accuracy:.2f}%")
        print(f"   Long-term: {ltm_accuracy:.2f}%")
        print(f"   Content: {ltm_content_similarity:.2f}%")
        print(f"   Episodic: {em_accuracy:.2f}%")
        print(f"   Spatial: {sm_accuracy:.2f}%")
        
        self.component_scores['memory'] = metrics
        return metrics
    
    def calculate_skill_similarity(self):
        """Calculate skill proficiency similarity"""
        print("\n" + "=" * 80)
        print("ANALYZING SKILL PROFICIENCY")
        print("=" * 80)
        
        metrics = {
            'component': 'Skills',
            'sub_metrics': {}
        }
        
        skills1 = self.brain1.cerebellum['motor_skills']
        skills2 = self.brain2.cerebellum['motor_skills']
        
        # Skill count accuracy
        count_match = len(skills1) == len(skills2)
        count_accuracy = 100.0 if count_match else (min(len(skills1), len(skills2)) / max(len(skills1), len(skills2)) * 100) if max(len(skills1), len(skills2)) > 0 else 0
        
        # Skill name matching
        skills1_names = set(skills1.keys())
        skills2_names = set(skills2.keys())
        common_skills = skills1_names & skills2_names
        
        name_accuracy = 100.0 if skills1_names == skills2_names else (len(common_skills) / len(skills1_names | skills2_names) * 100) if len(skills1_names | skills2_names) > 0 else 0
        
        # Proficiency similarity for common skills
        proficiency_diffs = []
        for skill_name in common_skills:
            prof1 = skills1[skill_name]['proficiency']
            prof2 = skills2[skill_name]['proficiency']
            diff = abs(prof1 - prof2)
            proficiency_diffs.append(1 - diff)  # Convert to similarity
        
        proficiency_similarity = (sum(proficiency_diffs) / len(proficiency_diffs) * 100) if proficiency_diffs else 0
        
        # Balance control similarity
        balance1 = self.brain1.cerebellum['balance_control']
        balance2 = self.brain2.cerebellum['balance_control']
        balance_similarity = (1 - abs(balance1 - balance2)) * 100
        
        metrics['sub_metrics'] = {
            'skill_count': {
                'brain1': len(skills1),
                'brain2': len(skills2),
                'accuracy': round(count_accuracy, 2),
                'perfect_match': count_match
            },
            'skill_names': {
                'common_skills': len(common_skills),
                'accuracy': round(name_accuracy, 2),
                'perfect_match': skills1_names == skills2_names
            },
            'proficiency': {
                'similarity': round(proficiency_similarity, 2),
                'common_skills_analyzed': len(common_skills)
            },
            'balance_control': {
                'brain1': round(balance1, 2),
                'brain2': round(balance2, 2),
                'similarity': round(balance_similarity, 2)
            }
        }
        
        # Overall skill similarity
        overall_similarity = (count_accuracy + name_accuracy + proficiency_similarity + balance_similarity) / 4
        metrics['overall_similarity'] = round(overall_similarity, 2)
        metrics['perfect_match'] = count_match and skills1_names == skills2_names and proficiency_similarity >= 99.0
        
        print(f"\n📊 Skill Similarity: {overall_similarity:.2f}%")
        print(f"   Count Accuracy: {count_accuracy:.2f}%")
        print(f"   Name Matching: {name_accuracy:.2f}%")
        print(f"   Proficiency: {proficiency_similarity:.2f}%")
        print(f"   Balance: {balance_similarity:.2f}%")
        
        self.component_scores['skills'] = metrics
        return metrics
    
    def calculate_emotional_similarity(self):
        """Calculate emotional intelligence similarity"""
        print("\n" + "=" * 80)
        print("ANALYZING EMOTIONAL INTELLIGENCE")
        print("=" * 80)
        
        metrics = {
            'component': 'Emotional Intelligence',
            'sub_metrics': {}
        }
        
        # Current emotion match
        emotion1 = self.brain1.amygdala['current_emotion']
        emotion2 = self.brain2.amygdala['current_emotion']
        emotion_match = emotion1 == emotion2
        
        # Emotion intensity similarity
        intensity1 = self.brain1.amygdala['emotion_intensity']
        intensity2 = self.brain2.amygdala['emotion_intensity']
        intensity_similarity = (1 - abs(intensity1 - intensity2)) * 100
        
        # Emotional memories count
        em1 = self.brain1.amygdala['emotional_memories']
        em2 = self.brain2.amygdala['emotional_memories']
        em_count_accuracy = 100.0 if len(em1) == len(em2) else (min(len(em1), len(em2)) / max(len(em1), len(em2)) * 100) if max(len(em1), len(em2)) > 0 else 0
        
        # Emotional diversity comparison
        emotions1 = [m.get('emotion', 'none') for m in em1]
        emotions2 = [m.get('emotion', 'none') for m in em2]
        
        unique1 = set(emotions1)
        unique2 = set(emotions2)
        diversity_similarity = 100.0 if unique1 == unique2 else (len(unique1 & unique2) / len(unique1 | unique2) * 100) if len(unique1 | unique2) > 0 else 0
        
        metrics['sub_metrics'] = {
            'current_emotion': {
                'brain1': emotion1,
                'brain2': emotion2,
                'match': emotion_match,
                'accuracy': 100.0 if emotion_match else 0.0
            },
            'emotion_intensity': {
                'brain1': round(intensity1, 2),
                'brain2': round(intensity2, 2),
                'similarity': round(intensity_similarity, 2)
            },
            'emotional_memories': {
                'brain1_count': len(em1),
                'brain2_count': len(em2),
                'accuracy': round(em_count_accuracy, 2)
            },
            'emotional_diversity': {
                'brain1_unique': len(unique1),
                'brain2_unique': len(unique2),
                'similarity': round(diversity_similarity, 2)
            }
        }
        
        overall_similarity = (
            (100.0 if emotion_match else 0.0) + 
            intensity_similarity + 
            em_count_accuracy + 
            diversity_similarity
        ) / 4
        
        metrics['overall_similarity'] = round(overall_similarity, 2)
        metrics['perfect_match'] = emotion_match and intensity_similarity >= 99.0 and em_count_accuracy >= 99.0
        
        print(f"\n📊 Emotional Similarity: {overall_similarity:.2f}%")
        print(f"   Current Emotion: {'✓ Match' if emotion_match else '✗ Different'}")
        print(f"   Intensity: {intensity_similarity:.2f}%")
        print(f"   Memory Count: {em_count_accuracy:.2f}%")
        print(f"   Diversity: {diversity_similarity:.2f}%")
        
        self.component_scores['emotional'] = metrics
        return metrics
    
    def calculate_habit_similarity(self):
        """Calculate habit and behavior similarity"""
        print("\n" + "=" * 80)
        print("ANALYZING HABITS AND BEHAVIORS")
        print("=" * 80)
        
        metrics = {
            'component': 'Habits',
            'sub_metrics': {}
        }
        
        habits1 = self.brain1.basal_ganglia['habits']
        habits2 = self.brain2.basal_ganglia['habits']
        
        # Habit count
        count_match = len(habits1) == len(habits2)
        count_accuracy = 100.0 if count_match else (min(len(habits1), len(habits2)) / max(len(habits1), len(habits2)) * 100) if max(len(habits1), len(habits2)) > 0 else 0
        
        # Habit actions comparison
        actions1 = [h.get('action', '') for h in habits1]
        actions2 = [h.get('action', '') for h in habits2]
        
        common_actions = set(actions1) & set(actions2)
        action_accuracy = 100.0 if set(actions1) == set(actions2) else (len(common_actions) / len(set(actions1) | set(actions2)) * 100) if len(set(actions1) | set(actions2)) > 0 else 0
        
        # Strength similarity for matching habits
        strength_similarities = []
        for h1 in habits1:
            for h2 in habits2:
                if h1.get('action') == h2.get('action'):
                    s1 = h1.get('strength', 0)
                    s2 = h2.get('strength', 0)
                    strength_similarities.append((1 - abs(s1 - s2)) * 100)
        
        avg_strength_similarity = sum(strength_similarities) / len(strength_similarities) if strength_similarities else 0
        
        metrics['sub_metrics'] = {
            'habit_count': {
                'brain1': len(habits1),
                'brain2': len(habits2),
                'accuracy': round(count_accuracy, 2),
                'perfect_match': count_match
            },
            'habit_actions': {
                'common_actions': len(common_actions),
                'accuracy': round(action_accuracy, 2)
            },
            'habit_strength': {
                'similarity': round(avg_strength_similarity, 2),
                'habits_compared': len(strength_similarities)
            }
        }
        
        overall_similarity = (count_accuracy + action_accuracy + avg_strength_similarity) / 3
        metrics['overall_similarity'] = round(overall_similarity, 2)
        metrics['perfect_match'] = count_match and action_accuracy >= 99.0 and avg_strength_similarity >= 99.0
        
        print(f"\n📊 Habit Similarity: {overall_similarity:.2f}%")
        print(f"   Count: {count_accuracy:.2f}%")
        print(f"   Actions: {action_accuracy:.2f}%")
        print(f"   Strength: {avg_strength_similarity:.2f}%")
        
        self.component_scores['habits'] = metrics
        return metrics
    
    def calculate_personality_similarity(self):
        """Calculate personality trait similarity"""
        print("\n" + "=" * 80)
        print("ANALYZING PERSONALITY TRAITS")
        print("=" * 80)
        
        metrics = {
            'component': 'Personality',
            'sub_metrics': {}
        }
        
        traits1 = self.brain1.cortex['frontal_lobe']['personality_traits']
        traits2 = self.brain2.cortex['frontal_lobe']['personality_traits']
        
        # Trait count
        count_match = len(traits1) == len(traits2)
        count_accuracy = 100.0 if count_match else (min(len(traits1), len(traits2)) / max(len(traits1), len(traits2)) * 100) if max(len(traits1), len(traits2)) > 0 else 0
        
        # Trait name matching
        names_match = set(traits1.keys()) == set(traits2.keys())
        name_accuracy = 100.0 if names_match else (len(set(traits1.keys()) & set(traits2.keys())) / len(set(traits1.keys()) | set(traits2.keys())) * 100) if len(set(traits1.keys()) | set(traits2.keys())) > 0 else 0
        
        # Value similarity for common traits
        value_similarities = []
        for trait in set(traits1.keys()) & set(traits2.keys()):
            val1 = traits1[trait]
            val2 = traits2[trait]
            similarity = (1 - abs(val1 - val2)) * 100
            value_similarities.append(similarity)
        
        avg_value_similarity = sum(value_similarities) / len(value_similarities) if value_similarities else 0
        
        metrics['sub_metrics'] = {
            'trait_count': {
                'brain1': len(traits1),
                'brain2': len(traits2),
                'accuracy': round(count_accuracy, 2),
                'perfect_match': count_match
            },
            'trait_names': {
                'common_traits': len(set(traits1.keys()) & set(traits2.keys())),
                'accuracy': round(name_accuracy, 2),
                'perfect_match': names_match
            },
            'trait_values': {
                'similarity': round(avg_value_similarity, 2),
                'traits_compared': len(value_similarities)
            }
        }
        
        overall_similarity = (count_accuracy + name_accuracy + avg_value_similarity) / 3
        metrics['overall_similarity'] = round(overall_similarity, 2)
        metrics['perfect_match'] = count_match and names_match and avg_value_similarity >= 99.0
        
        print(f"\n📊 Personality Similarity: {overall_similarity:.2f}%")
        print(f"   Count: {count_accuracy:.2f}%")
        print(f"   Names: {name_accuracy:.2f}%")
        print(f"   Values: {avg_value_similarity:.2f}%")
        
        self.component_scores['personality'] = metrics
        return metrics
    
    def calculate_consciousness_similarity(self):
        """Calculate consciousness state similarity"""
        print("\n" + "=" * 80)
        print("ANALYZING CONSCIOUSNESS STATE")
        print("=" * 80)
        
        metrics = {
            'component': 'Consciousness',
            'sub_metrics': {}
        }
        
        # Awareness level
        awareness1 = self.brain1.consciousness['awareness_level']
        awareness2 = self.brain2.consciousness['awareness_level']
        awareness_similarity = (1 - abs(awareness1 - awareness2)) * 100
        
        # Self-awareness
        sa1 = self.brain1.consciousness['self_awareness']
        sa2 = self.brain2.consciousness['self_awareness']
        sa_match = sa1 == sa2
        
        # Thought count
        thoughts1 = len(self.brain1.consciousness['current_thoughts'])
        thoughts2 = len(self.brain2.consciousness['current_thoughts'])
        thoughts_accuracy = 100.0 if thoughts1 == thoughts2 else (min(thoughts1, thoughts2) / max(thoughts1, thoughts2) * 100) if max(thoughts1, thoughts2) > 0 else 0
        
        # Goals
        goals1 = len(self.brain1.prefrontal_cortex['goals'])
        goals2 = len(self.brain2.prefrontal_cortex['goals'])
        goals_accuracy = 100.0 if goals1 == goals2 else (min(goals1, goals2) / max(goals1, goals2) * 100) if max(goals1, goals2) > 0 else 0
        
        # Impulse control
        impulse1 = self.brain1.prefrontal_cortex['impulse_control']
        impulse2 = self.brain2.prefrontal_cortex['impulse_control']
        impulse_similarity = (1 - abs(impulse1 - impulse2)) * 100
        
        metrics['sub_metrics'] = {
            'awareness_level': {
                'brain1': round(awareness1, 2),
                'brain2': round(awareness2, 2),
                'similarity': round(awareness_similarity, 2)
            },
            'self_awareness': {
                'brain1': sa1,
                'brain2': sa2,
                'match': sa_match,
                'accuracy': 100.0 if sa_match else 0.0
            },
            'thoughts': {
                'brain1': thoughts1,
                'brain2': thoughts2,
                'accuracy': round(thoughts_accuracy, 2)
            },
            'goals': {
                'brain1': goals1,
                'brain2': goals2,
                'accuracy': round(goals_accuracy, 2)
            },
            'impulse_control': {
                'brain1': round(impulse1, 2),
                'brain2': round(impulse2, 2),
                'similarity': round(impulse_similarity, 2)
            }
        }
        
        overall_similarity = (
            awareness_similarity + 
            (100.0 if sa_match else 0.0) + 
            thoughts_accuracy + 
            goals_accuracy + 
            impulse_similarity
        ) / 5
        
        metrics['overall_similarity'] = round(overall_similarity, 2)
        metrics['perfect_match'] = all([
            awareness_similarity >= 99.0,
            sa_match,
            thoughts_accuracy >= 99.0,
            goals_accuracy >= 99.0,
            impulse_similarity >= 99.0
        ])
        
        print(f"\n📊 Consciousness Similarity: {overall_similarity:.2f}%")
        print(f"   Awareness: {awareness_similarity:.2f}%")
        print(f"   Self-awareness: {'✓ Match' if sa_match else '✗ Different'}")
        print(f"   Thoughts: {thoughts_accuracy:.2f}%")
        print(f"   Goals: {goals_accuracy:.2f}%")
        print(f"   Impulse Control: {impulse_similarity:.2f}%")
        
        self.component_scores['consciousness'] = metrics
        return metrics
    
    def calculate_neurotransmitter_similarity(self):
        """Calculate neurotransmitter balance similarity"""
        print("\n" + "=" * 80)
        print("ANALYZING NEUROTRANSMITTER BALANCE")
        print("=" * 80)
        
        metrics = {
            'component': 'Neurotransmitters',
            'sub_metrics': {}
        }
        
        nt1 = self.brain1.neurotransmitters
        nt2 = self.brain2.neurotransmitters
        
        similarities = {}
        for nt_name in nt1.keys():
            val1 = nt1[nt_name]
            val2 = nt2[nt_name]
            similarity = (1 - abs(val1 - val2)) * 100
            similarities[nt_name] = {
                'brain1': round(val1, 4),
                'brain2': round(val2, 4),
                'similarity': round(similarity, 2),
                'perfect_match': abs(val1 - val2) < 0.001
            }
        
        metrics['sub_metrics'] = similarities
        
        overall_similarity = sum(s['similarity'] for s in similarities.values()) / len(similarities)
        metrics['overall_similarity'] = round(overall_similarity, 2)
        metrics['perfect_match'] = all(s['perfect_match'] for s in similarities.values())
        
        print(f"\n📊 Neurotransmitter Similarity: {overall_similarity:.2f}%")
        for nt_name, data in similarities.items():
            print(f"   {nt_name.capitalize():<18} {data['similarity']:.2f}%")
        
        self.component_scores['neurotransmitters'] = metrics
        return metrics
    
    def calculate_neural_network_similarity(self):
        """Calculate neural network similarity"""
        print("\n" + "=" * 80)
        print("ANALYZING NEURAL NETWORK")
        print("=" * 80)
        
        metrics = {
            'component': 'Neural Network',
            'sub_metrics': {}
        }
        
        # Synaptic weights similarity
        weights1 = self.brain1.neural_network['synaptic_weights']
        weights2 = self.brain2.neural_network['synaptic_weights']
        
        # Calculate correlation coefficient
        correlation = np.corrcoef(weights1.flatten(), weights2.flatten())[0, 1]
        correlation_percentage = (correlation + 1) / 2 * 100  # Convert from [-1,1] to [0,100]
        
        # Calculate mean squared error
        mse = np.mean((weights1 - weights2) ** 2)
        mse_similarity = max(0, (1 - mse) * 100)
        
        # Plasticity rate
        plasticity1 = self.brain1.neural_network['plasticity_rate']
        plasticity2 = self.brain2.neural_network['plasticity_rate']
        plasticity_similarity = (1 - abs(plasticity1 - plasticity2)) * 100
        
        metrics['sub_metrics'] = {
            'synaptic_weights': {
                'correlation': round(correlation, 4),
                'correlation_percentage': round(correlation_percentage, 2),
                'mse': round(mse, 6),
                'mse_similarity': round(mse_similarity, 2)
            },
            'plasticity_rate': {
                'brain1': round(plasticity1, 4),
                'brain2': round(plasticity2, 4),
                'similarity': round(plasticity_similarity, 2)
            }
        }
        
        overall_similarity = (correlation_percentage + mse_similarity + plasticity_similarity) / 3
        metrics['overall_similarity'] = round(overall_similarity, 2)
        metrics['perfect_match'] = correlation >= 0.999 and mse < 0.001 and plasticity_similarity >= 99.0
        
        print(f"\n📊 Neural Network Similarity: {overall_similarity:.2f}%")
        print(f"   Correlation: {correlation_percentage:.2f}%")
        print(f"   MSE Similarity: {mse_similarity:.2f}%")
        print(f"   Plasticity: {plasticity_similarity:.2f}%")
        
        self.component_scores['neural_network'] = metrics
        return metrics
    
    def calculate_overall_metrics(self):
        """Calculate comprehensive metrics including AUC and accuracy"""
        print("\n" + "=" * 80)
        print("CALCULATING COMPREHENSIVE METRICS")
        print("=" * 80)
        
        # Run all component comparisons
        self.calculate_memory_similarity()
        self.calculate_skill_similarity()
        self.calculate_emotional_similarity()
        self.calculate_habit_similarity()
        self.calculate_personality_similarity()
        self.calculate_consciousness_similarity()
        self.calculate_neurotransmitter_similarity()
        self.calculate_neural_network_similarity()
        
        # Calculate overall similarity
        component_similarities = [comp['overall_similarity'] for comp in self.component_scores.values()]
        overall_similarity = sum(component_similarities) / len(component_similarities)
        
        # Calculate accuracy (percentage of perfect matches)
        perfect_matches = sum(1 for comp in self.component_scores.values() if comp.get('perfect_match', False))
        accuracy = (perfect_matches / len(self.component_scores)) * 100
        
        # Calculate AUC (Area Under Curve) - using trapezoidal rule
        # Sort similarities for AUC calculation
        sorted_similarities = sorted(component_similarities)
        n = len(sorted_similarities)
        x = np.linspace(0, 1, n)
        y = np.array(sorted_similarities) / 100  # Normalize to [0, 1]
        auc = np.trapz(y, x)
        
        # Calculate confidence intervals
        std_dev = np.std(component_similarities)
        confidence_95 = 1.96 * (std_dev / np.sqrt(len(component_similarities)))
        
        self.metrics = {
            'overall_similarity': round(overall_similarity, 2),
            'accuracy': round(accuracy, 2),
            'auc': round(auc, 4),
            'perfect_component_matches': perfect_matches,
            'total_components': len(self.component_scores),
            'standard_deviation': round(std_dev, 2),
            'confidence_interval_95': round(confidence_95, 2),
            'component_scores': self.component_scores,
            'brain1_id': self.brain1.brain_id,
            'brain2_id': self.brain2.brain_id,
            'comparison_timestamp': datetime.now().isoformat()
        }
        
        return self.metrics
    
    def _calculate_content_similarity(self, list1, list2):
        """Calculate content similarity between two lists of memories"""
        if not list1 or not list2:
            return 0.0
        
        # Compare content strings
        contents1 = [str(item.get('content', '')) for item in list1]
        contents2 = [str(item.get('content', '')) for item in list2]
        
        matches = sum(1 for c1, c2 in zip(contents1, contents2) if c1 == c2)
        similarity = (matches / max(len(contents1), len(contents2))) * 100
        
        return similarity
    
    def generate_svg_metrics(self, filename=None):
        """Generate beautiful SVG visualization of comparison metrics"""
        if not filename:
            filename = f"comparison_{self.brain1.brain_id}_vs_{self.brain2.brain_id}.svg"
        
        print(f"\n📊 Generating SVG metrics visualization...")
        
        width = 1400
        height = 1000
        
        svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
    <!-- Background -->
    <defs>
        <linearGradient id="bgGradient" x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" style="stop-color:#1a1a2e;stop-opacity:1" />
            <stop offset="100%" style="stop-color:#16213e;stop-opacity:1" />
        </linearGradient>
    </defs>
    <rect width="{width}" height="{height}" fill="url(#bgGradient)"/>
    
    <!-- Title -->
    <text x="700" y="50" font-family="Arial, sans-serif" font-size="32" font-weight="bold" text-anchor="middle" fill="#ffffff">
        Brain Comparison Metrics
    </text>
    <text x="700" y="80" font-family="Arial, sans-serif" font-size="16" text-anchor="middle" fill="#a0a0a0">
        {self.brain1.brain_id} vs {self.brain2.brain_id}
    </text>
    
    <!-- Main Metrics Panel -->
    <rect x="50" y="110" width="1300" height="180" fill="#0f3460" rx="15" opacity="0.8"/>
    
    <!-- Overall Similarity Circle -->
    <circle cx="200" cy="200" r="70" fill="none" stroke="#2a2a3e" stroke-width="12"/>
    <circle cx="200" cy="200" r="70" fill="none" stroke="{self._get_color(self.metrics['overall_similarity'])}" stroke-width="12"
            stroke-dasharray="{2 * 3.14159 * 70 * self.metrics['overall_similarity'] / 100} {2 * 3.14159 * 70}"
            transform="rotate(-90 200 200)"/>
    <text x="200" y="195" font-family="Arial, sans-serif" font-size="36" font-weight="bold" text-anchor="middle" fill="#ffffff">
        {self.metrics['overall_similarity']:.1f}%
    </text>
    <text x="200" y="220" font-family="Arial, sans-serif" font-size="14" text-anchor="middle" fill="#a0a0a0">
        Overall Similarity
    </text>
    
    <!-- Accuracy Box -->
    <rect x="350" y="140" width="280" height="120" fill="#1a1a2e" rx="10"/>
    <text x="490" y="175" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" fill="#ffffff">
        ACCURACY
    </text>
    <text x="490" y="220" font-family="Arial, sans-serif" font-size="42" font-weight="bold" text-anchor="middle" fill="#00ff88">
        {self.metrics['accuracy']:.1f}%
    </text>
    <text x="490" y="245" font-family="Arial, sans-serif" font-size="12" text-anchor="middle" fill="#a0a0a0">
        {self.metrics['perfect_component_matches']}/{self.metrics['total_components']} Perfect Matches
    </text>
    
    <!-- AUC Box -->
    <rect x="670" y="140" width="280" height="120" fill="#1a1a2e" rx="10"/>
    <text x="810" y="175" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" fill="#ffffff">
        AUC SCORE
    </text>
    <text x="810" y="220" font-family="Arial, sans-serif" font-size="42" font-weight="bold" text-anchor="middle" fill="#ff6b6b">
        {self.metrics['auc']:.4f}
    </text>
    <text x="810" y="245" font-family="Arial, sans-serif" font-size="12" text-anchor="middle" fill="#a0a0a0">
        Area Under Curve
    </text>
    
    <!-- Confidence Interval Box -->
    <rect x="990" y="140" width="330" height="120" fill="#1a1a2e" rx="10"/>
    <text x="1155" y="175" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" fill="#ffffff">
        CONFIDENCE (95%)
    </text>
    <text x="1155" y="220" font-family="Arial, sans-serif" font-size="42" font-weight="bold" text-anchor="middle" fill="#4ecdc4">
        ±{self.metrics['confidence_interval_95']:.2f}%
    </text>
    <text x="1155" y="245" font-family="Arial, sans-serif" font-size="12" text-anchor="middle" fill="#a0a0a0">
        Std Dev: {self.metrics['standard_deviation']:.2f}%
    </text>
    
    <!-- Component Scores -->
    <text x="50" y="330" font-family="Arial, sans-serif" font-size="22" font-weight="bold" fill="#ffffff">
        Component Similarity Scores
    </text>
'''
        
        # Component bars
        y_pos = 370
        bar_height = 50
        bar_spacing = 70
        max_bar_width = 900
        
        for i, (component, data) in enumerate(self.component_scores.items()):
            similarity = data['overall_similarity']
            bar_width = (similarity / 100) * max_bar_width
            color = self._get_color(similarity)
            
            # Background bar
            svg += f'''
    <!-- {component.upper()} -->
    <rect x="50" y="{y_pos}" width="{max_bar_width}" height="{bar_height}" fill="#2a2a3e" rx="8"/>
    <rect x="50" y="{y_pos}" width="{bar_width}" height="{bar_height}" fill="{color}" rx="8"/>
    <text x="60" y="{y_pos + 32}" font-family="Arial, sans-serif" font-size="16" font-weight="bold" fill="#ffffff">
        {component.upper()}
    </text>
    <text x="{950 - 10}" y="{y_pos + 32}" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#ffffff" text-anchor="end">
        {similarity:.1f}%
    </text>
'''
            
            # Perfect match indicator
            if data.get('perfect_match', False):
                svg += f'''
    <circle cx="{970}" cy="{y_pos + 25}" r="15" fill="#00ff88"/>
    <text x="{970}" y="{y_pos + 32}" font-family="Arial, sans-serif" font-size="18" font-weight="bold" text-anchor="middle" fill="#000000">✓</text>
'''
            
            y_pos += bar_spacing
        
        # Legend
        svg += f'''
    <!-- Legend -->
    <rect x="1000" y="370" width="350" height="550" fill="#1a1a2e" rx="15" opacity="0.9"/>
    <text x="1175" y="410" font-family="Arial, sans-serif" font-size="20" font-weight="bold" text-anchor="middle" fill="#ffffff">
        Detailed Breakdown
    </text>
    
    <text x="1020" y="450" font-family="Arial, sans-serif" font-size="14" fill="#a0a0a0">
        Memory System:
    </text>
    <text x="1020" y="475" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Short-term: {self.component_scores['memory']['sub_metrics']['short_term_memory']['accuracy']:.1f}%
    </text>
    <text x="1020" y="495" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Long-term: {self.component_scores['memory']['sub_metrics']['long_term_memory']['count_accuracy']:.1f}%
    </text>
    <text x="1020" y="515" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Content: {self.component_scores['memory']['sub_metrics']['long_term_memory']['content_similarity']:.1f}%
    </text>
    
    <text x="1020" y="550" font-family="Arial, sans-serif" font-size="14" fill="#a0a0a0">
        Skills:
    </text>
    <text x="1020" y="575" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Count: {self.component_scores['skills']['sub_metrics']['skill_count']['accuracy']:.1f}%
    </text>
    <text x="1020" y="595" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Proficiency: {self.component_scores['skills']['sub_metrics']['proficiency']['similarity']:.1f}%
    </text>
    
    <text x="1020" y="630" font-family="Arial, sans-serif" font-size="14" fill="#a0a0a0">
        Emotional Intelligence:
    </text>
    <text x="1020" y="655" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Current: {self.component_scores['emotional']['sub_metrics']['current_emotion']['accuracy']:.1f}%
    </text>
    <text x="1020" y="675" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Intensity: {self.component_scores['emotional']['sub_metrics']['emotion_intensity']['similarity']:.1f}%
    </text>
    
    <text x="1020" y="710" font-family="Arial, sans-serif" font-size="14" fill="#a0a0a0">
        Neurotransmitters:
    </text>
    <text x="1020" y="735" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Dopamine: {self.component_scores['neurotransmitters']['sub_metrics']['dopamine']['similarity']:.1f}%
    </text>
    <text x="1020" y="755" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Serotonin: {self.component_scores['neurotransmitters']['sub_metrics']['serotonin']['similarity']:.1f}%
    </text>
    
    <text x="1020" y="790" font-family="Arial, sans-serif" font-size="14" fill="#a0a0a0">
        Neural Network:
    </text>
    <text x="1020" y="815" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Correlation: {self.component_scores['neural_network']['sub_metrics']['synaptic_weights']['correlation_percentage']:.1f}%
    </text>
    <text x="1020" y="835" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Plasticity: {self.component_scores['neural_network']['sub_metrics']['plasticity_rate']['similarity']:.1f}%
    </text>
    
    <text x="1020" y="870" font-family="Arial, sans-serif" font-size="14" fill="#a0a0a0">
        Consciousness:
    </text>
    <text x="1020" y="895" font-family="Arial, sans-serif" font-size="12" fill="#ffffff">
        • Awareness: {self.component_scores['consciousness']['sub_metrics']['awareness_level']['similarity']:.1f}%
    </text>
'''
        
        # Footer
        svg += f'''
    <!-- Footer -->
    <text x="700" y="970" font-family="Arial, sans-serif" font-size="12" text-anchor="middle" fill="#808080">
        Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")} | Perfect Match = 100% Similarity
    </text>
</svg>'''
        
        with open(filename, 'w', encoding='utf-8') as f:  # <-- Add encoding
            f.write(svg)
        
        print(f"✓ SVG metrics saved: {filename}")
        return filename
    
    def _get_color(self, percentage):
        """Get color based on similarity percentage"""
        if percentage >= 95:
            return "#00ff88"  # Perfect green
        elif percentage >= 80:
            return "#4ecdc4"  # Cyan
        elif percentage >= 60:
            return "#ffe66d"  # Yellow
        elif percentage >= 40:
            return "#ff9f1c"  # Orange
        else:
            return "#ff6b6b"  # Red
    
    def generate_detailed_report(self, filename=None):
        """Generate detailed text report"""
        if not filename:
            filename = f"comparison_report_{self.brain1.brain_id}_vs_{self.brain2.brain_id}.txt"
        
        print(f"\n📄 Generating detailed text report...")
        
        report = []
        report.append("=" * 100)
        report.append("BRAIN COMPARISON DETAILED REPORT")
        report.append("=" * 100)
        report.append(f"\nBrain 1: {self.brain1.brain_id}")
        report.append(f"Brain 2: {self.brain2.brain_id}")
        report.append(f"Comparison Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("\n" + "=" * 100)
        report.append("SUMMARY METRICS")
        report.append("=" * 100)
        report.append(f"\nOverall Similarity:     {self.metrics['overall_similarity']:.2f}%")
        report.append(f"Accuracy:               {self.metrics['accuracy']:.2f}%")
        report.append(f"AUC Score:              {self.metrics['auc']:.4f}")
        report.append(f"Perfect Matches:        {self.metrics['perfect_component_matches']}/{self.metrics['total_components']}")
        report.append(f"Standard Deviation:     {self.metrics['standard_deviation']:.2f}%")
        report.append(f"95% Confidence:         ±{self.metrics['confidence_interval_95']:.2f}%")
        
        report.append("\n" + "=" * 100)
        report.append("COMPONENT-BY-COMPONENT ANALYSIS")
        report.append("=" * 100)
        
        for component, data in self.component_scores.items():
            report.append(f"\n{component.upper()}")
            report.append("-" * 100)
            report.append(f"Overall Similarity: {data['overall_similarity']:.2f}%")
            report.append(f"Perfect Match: {'YES ✓' if data.get('perfect_match', False) else 'NO ✗'}")
            report.append("\nSub-metrics:")
            
            for sub_name, sub_data in data['sub_metrics'].items():
                report.append(f"\n  {sub_name}:")
                for key, value in sub_data.items():
                    if isinstance(value, (int, float)):
                        report.append(f"    {key}: {value}")
                    else:
                        report.append(f"    {key}: {value}")
        
        report.append("\n" + "=" * 100)
        report.append("CONCLUSION")
        report.append("=" * 100)
        
        if self.metrics['overall_similarity'] >= 99.5:
            conclusion = "The brains are PERFECTLY ENTANGLED with near-identical states."
        elif self.metrics['overall_similarity'] >= 95:
            conclusion = "The brains are HIGHLY SIMILAR with excellent entanglement."
        elif self.metrics['overall_similarity'] >= 80:
            conclusion = "The brains are SIMILAR with good entanglement quality."
        elif self.metrics['overall_similarity'] >= 60:
            conclusion = "The brains are MODERATELY SIMILAR with partial entanglement."
        else:
            conclusion = "The brains are DIFFERENT with weak or no entanglement."
        
        report.append(f"\n{conclusion}")
        report.append(f"\nThe quantum entanglement achieved {self.metrics['accuracy']:.1f}% accuracy")
        report.append(f"across {self.metrics['total_components']} major brain components.")
        
        report.append("\n" + "=" * 100)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write('\n'.join(report))
        
        print(f"✓ Text report saved: {filename}")
        return filename
    
    def generate_json_report(self, filename=None):
        """Generate JSON report with all metrics"""
        if not filename:
            filename = f"comparison_metrics_{self.brain1.brain_id}_vs_{self.brain2.brain_id}.json"
        
        print(f"\n💾 Generating JSON report...")
        
        with open(filename, 'w') as f:
            json.dump(self.metrics, f, indent=2, default=str)
        
        print(f"✓ JSON report saved: {filename}")
        return filename
    
    def run_complete_comparison(self):
        """Run complete comparison and generate all reports"""
        print("\n" + "⚛️ " * 50)
        print("STARTING COMPREHENSIVE BRAIN COMPARISON")
        print("⚛️ " * 50)
        
        # Calculate all metrics
        self.calculate_overall_metrics()
        
        # Generate visualizations and reports
        svg_file = self.generate_svg_metrics()
        text_file = self.generate_detailed_report()
        json_file = self.generate_json_report()
        
        # Print summary
        print("\n" + "=" * 100)
        print("COMPARISON COMPLETE")
        print("=" * 100)
        print(f"\n📊 RESULTS SUMMARY:")
        print(f"   Overall Similarity: {self.metrics['overall_similarity']:.2f}%")
        print(f"   Accuracy: {self.metrics['accuracy']:.2f}%")
        print(f"   AUC Score: {self.metrics['auc']:.4f}")
        print(f"   Perfect Matches: {self.metrics['perfect_component_matches']}/{self.metrics['total_components']}")
        
        if self.metrics['overall_similarity'] >= 99.5:
            print(f"\n   ✅ PERFECT ENTANGLEMENT! Brains are virtually identical!")
        elif self.metrics['overall_similarity'] >= 95:
            print(f"\n   ✅ EXCELLENT ENTANGLEMENT! Very high similarity achieved!")
        elif self.metrics['overall_similarity'] >= 80:
            print(f"\n   ✓ GOOD ENTANGLEMENT! High similarity achieved!")
        else:
            print(f"\n   ⚠️  Entanglement quality could be improved.")
        
        print(f"\n📁 Generated Files:")
        print(f"   • {svg_file} (Visual metrics)")
        print(f"   • {text_file} (Detailed report)")
        print(f"   • {json_file} (Raw data)")
        
        print("\n" + "⚛️ " * 50 + "\n")
        
        return {
            'svg': svg_file,
            'text': text_file,
            'json': json_file,
            'metrics': self.metrics
        }


# MAIN PROGRAM
if __name__ == "__main__":
    print("\n" + "⚛️ " * 50)
    print("\nBRAIN COMPARISON & METRICS SYSTEM")
    print("Compare two brains and generate similarity metrics")
    print("\n" + "⚛️ " * 50)
    
    # Get brain IDs
    brain1_id = input("\nEnter FIRST Brain ID: ").strip()
    if not brain1_id:
        print("❌ Brain ID required!")
        sys.exit(1)
    
    brain2_id = input("Enter SECOND Brain ID: ").strip()
    if not brain2_id:
        print("❌ Brain ID required!")
        sys.exit(1)
    
    # Load brains
    print(f"\n🔍 Loading brains...")
    try:
        # Try loading as different brain types
        try:
            brain1 = ArtificialBrain.load_from_file(brain1_id)
        except:
            brain1 = BlankArtificialBrain.load_from_file(brain1_id)
        
        try:
            brain2 = ArtificialBrain.load_from_file(brain2_id)
        except:
            brain2 = BlankArtificialBrain.load_from_file(brain2_id)
        
        print(f"✓ Brain 1 loaded: {brain1.brain_id}")
        print(f"✓ Brain 2 loaded: {brain2.brain_id}")
        
    except Exception as e:
        print(f"❌ Error loading brains: {e}")
        sys.exit(1)
    
    # Create comparison system
    comparator = BrainComparisonMetrics(brain1, brain2)
    
    # Run complete comparison
    results = comparator.run_complete_comparison()
    
    print(f"\n🎉 Comparison complete!")
    print(f"\nOpen '{results['svg']}' to view the visual metrics dashboard!")