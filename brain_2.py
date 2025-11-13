import json
import pickle
import numpy as np
from datetime import datetime
from collections import deque
import random
import os

class BlankArtificialBrain:
    """
    Blank artificial brain with all components but zero knowledge, 
    zero features, zero memories, and zero learned behaviors
    """
    
    def __init__(self, brain_id="blank_brain"):
        self.brain_id = brain_id
        self.filepath = f"{brain_id}_state.pkl"
        
        # CEREBRAL CORTEX - Higher cognitive functions (EMPTY)
        self.cortex = {
            'frontal_lobe': {
                'decision_making': [],
                'planning': [],
                'problem_solving': [],
                'personality_traits': {}  # NO DEFAULT TRAITS
            },
            'parietal_lobe': {
                'sensory_integration': [],
                'spatial_awareness': []
            },
            'temporal_lobe': {
                'auditory_processing': [],
                'language_comprehension': []
            },
            'occipital_lobe': {
                'visual_processing': []
            }
        }
        
        # HIPPOCAMPUS - Memory formation and retrieval (EMPTY)
        self.hippocampus = {
            'short_term_memory': deque(maxlen=20),
            'long_term_memory': [],
            'spatial_memory': {},
            'episodic_memory': []
        }
        
        # AMYGDALA - Emotions and emotional memory (NEUTRAL)
        self.amygdala = {
            'current_emotion': 'none',
            'emotion_intensity': 0.0,
            'emotional_memories': [],
            'fear_responses': [],
            'pleasure_responses': []
        }
        
        # CEREBELLUM - Motor control and coordination (NO SKILLS)
        self.cerebellum = {
            'motor_skills': {},
            'balance_control': 0.0,
            'learned_movements': []
        }
        
        # THALAMUS - Sensory relay station (EMPTY)
        self.thalamus = {
            'sensory_input_buffer': deque(maxlen=10),
            'motor_output_buffer': deque(maxlen=10)
        }
        
        # HYPOTHALAMUS - Homeostasis and drives (BASELINE)
        self.hypothalamus = {
            'hunger': 0.0,
            'thirst': 0.0,
            'sleep_drive': 0.0,
            'temperature_regulation': 37.0,
            'circadian_rhythm': 0
        }
        
        # BASAL GANGLIA - Action selection and habits (NO HABITS)
        self.basal_ganglia = {
            'habits': [],
            'action_selection': [],
            'reward_history': []
        }
        
        # BRAIN STEM - Basic life functions (MINIMAL)
        self.brain_stem = {
            'breathing_rate': 12,
            'heart_rate': 60,
            'alertness_level': 0.5,
            'reflexes': []
        }
        
        # PREFRONTAL CORTEX - Executive functions (EMPTY)
        self.prefrontal_cortex = {
            'working_memory': deque(maxlen=7),
            'attention_focus': None,
            'goals': [],
            'impulse_control': 0.5
        }
        
        # NEURAL NETWORK - Simplified neural connections (RANDOM/UNTRAINED)
        self.neural_network = {
            'synaptic_weights': np.random.rand(100, 100) * 0.01,  # Very weak connections
            'neural_pathways': {},
            'plasticity_rate': 0.0
        }
        
        # NEUROTRANSMITTERS (BASELINE ONLY)
        self.neurotransmitters = {
            'dopamine': 0.0,
            'serotonin': 0.0,
            'norepinephrine': 0.0,
            'acetylcholine': 0.0,
            'gaba': 0.0,
            'glutamate': 0.0
        }
        
        # CONSCIOUSNESS STATE (MINIMAL)
        self.consciousness = {
            'awareness_level': 0.0,
            'self_awareness': False,
            'current_thoughts': [],
            'attention_span': 0
        }
        
        # METADATA
        self.creation_time = datetime.now()
        self.total_experiences = 0
        self.age_in_cycles = 0
        
    def process_sensory_input(self, input_type, data):
        """Simulate sensory processing through thalamus"""
        self.thalamus['sensory_input_buffer'].append({
            'type': input_type,
            'data': data,
            'timestamp': datetime.now()
        })
        
        # Route to appropriate cortex region
        if input_type == 'visual':
            self.cortex['occipital_lobe']['visual_processing'].append(data)
        elif input_type == 'auditory':
            self.cortex['temporal_lobe']['auditory_processing'].append(data)
        
        self.total_experiences += 1
        return f"Processed {input_type} input: {data}"
    
    def form_memory(self, content, memory_type='episodic'):
        """Create memories through hippocampus"""
        memory = {
            'content': content,
            'timestamp': datetime.now(),
            'emotional_tag': self.amygdala['current_emotion'],
            'importance': random.uniform(0, 1)
        }
        
        # Add to short-term memory
        self.hippocampus['short_term_memory'].append(memory)
        
        # Consolidate important memories to long-term
        if memory['importance'] > 0.7:
            self.hippocampus['long_term_memory'].append(memory)
            
        if memory_type == 'episodic':
            self.hippocampus['episodic_memory'].append(memory)
        
        self.total_experiences += 1
        return f"Memory formed: {content}"
    
    def process_emotion(self, emotion, intensity):
        """Process emotions through amygdala"""
        self.amygdala['current_emotion'] = emotion
        self.amygdala['emotion_intensity'] = intensity
        
        # Adjust neurotransmitters
        if emotion in ['happy', 'joy']:
            self.neurotransmitters['dopamine'] += 0.1
            self.neurotransmitters['serotonin'] += 0.1
        elif emotion in ['fear', 'anxiety']:
            self.neurotransmitters['norepinephrine'] += 0.2
        elif emotion == 'calm':
            self.neurotransmitters['gaba'] += 0.1
        
        # Normalize neurotransmitters
        for nt in self.neurotransmitters:
            self.neurotransmitters[nt] = max(0, min(1, self.neurotransmitters[nt]))
        
        # Store emotional memory
        self.amygdala['emotional_memories'].append({
            'emotion': emotion,
            'intensity': intensity,
            'timestamp': datetime.now()
        })
        
        self.total_experiences += 1
        return f"Emotion processed: {emotion} (intensity: {intensity})"
    
    def make_decision(self, options, context):
        """Executive decision making through prefrontal cortex"""
        # Store in working memory
        self.prefrontal_cortex['working_memory'].append({
            'options': options,
            'context': context
        })
        
        # Simple decision algorithm
        scores = []
        for option in options:
            score = random.random()
            
            # Emotional influence
            if self.amygdala['current_emotion'] == 'fear':
                score *= 0.5
            elif self.amygdala['current_emotion'] == 'happy':
                score *= 1.2
            
            # Memory influence
            for memory in self.hippocampus['long_term_memory'][-10:]:
                if option in str(memory.get('content', '')):
                    score *= 1.1
            
            scores.append(score)
        
        decision = options[scores.index(max(scores))]
        
        self.cortex['frontal_lobe']['decision_making'].append({
            'decision': decision,
            'options': options,
            'context': context,
            'timestamp': datetime.now()
        })
        
        self.total_experiences += 1
        return decision
    
    def learn_skill(self, skill_name, practice_data):
        """Learn motor or cognitive skills through cerebellum and cortex"""
        if skill_name not in self.cerebellum['motor_skills']:
            self.cerebellum['motor_skills'][skill_name] = {
                'proficiency': 0.0,
                'practice_sessions': 0
            }
        
        # Improve with practice
        self.cerebellum['motor_skills'][skill_name]['practice_sessions'] += 1
        improvement = 0.1 * (1 - self.cerebellum['motor_skills'][skill_name]['proficiency'])
        self.cerebellum['motor_skills'][skill_name]['proficiency'] += improvement
        
        # Neural plasticity - strengthen connections
        self.neural_network['plasticity_rate'] += 0.001
        
        self.form_memory(f"Learned skill: {skill_name}", 'procedural')
        
        self.total_experiences += 1
        return f"Skill '{skill_name}' proficiency: {self.cerebellum['motor_skills'][skill_name]['proficiency']:.2f}"
    
    def regulate_homeostasis(self):
        """Maintain internal balance through hypothalamus"""
        # Increase drives over time
        self.hypothalamus['hunger'] += 0.05
        self.hypothalamus['thirst'] += 0.04
        self.hypothalamus['sleep_drive'] += 0.03
        
        # Circadian rhythm
        self.hypothalamus['circadian_rhythm'] = (self.hypothalamus['circadian_rhythm'] + 1) % 24
        
        # Cap values
        for drive in ['hunger', 'thirst', 'sleep_drive']:
            self.hypothalamus[drive] = min(1.0, self.hypothalamus[drive])
        
        # Generate needs-based motivation
        if self.hypothalamus['hunger'] > 0.7:
            self.prefrontal_cortex['goals'].append('find_food')
        if self.hypothalamus['sleep_drive'] > 0.8:
            self.brain_stem['alertness_level'] *= 0.9
    
    def form_habit(self, action, reward):
        """Create habits through basal ganglia"""
        habit = {
            'action': action,
            'reward': reward,
            'strength': 0.1,
            'repetitions': 1
        }
        
        # Check if habit exists
        existing = None
        for h in self.basal_ganglia['habits']:
            if h['action'] == action:
                existing = h
                break
        
        if existing:
            existing['repetitions'] += 1
            existing['strength'] = min(1.0, existing['strength'] + 0.1)
        else:
            self.basal_ganglia['habits'].append(habit)
        
        # Dopamine release for reward
        self.neurotransmitters['dopamine'] += reward * 0.1
        self.basal_ganglia['reward_history'].append(reward)
        
        self.total_experiences += 1
        return f"Habit formed/strengthened: {action}"
    
    def think(self, topic):
        """Conscious thought process"""
        thought = {
            'topic': topic,
            'timestamp': datetime.now(),
            'coherence': self.consciousness['awareness_level'],
            'related_memories': []
        }
        
        # Retrieve related memories
        for memory in self.hippocampus['long_term_memory'][-20:]:
            if topic.lower() in str(memory.get('content', '')).lower():
                thought['related_memories'].append(memory)
        
        self.consciousness['current_thoughts'].append(thought)
        self.prefrontal_cortex['working_memory'].append(thought)
        
        # Increase acetylcholine (attention/learning)
        self.neurotransmitters['acetylcholine'] += 0.05
        
        self.total_experiences += 1
        return f"Thinking about: {topic}"
    
    def sleep(self, duration=8):
        """Sleep cycle for memory consolidation"""
        # Memory consolidation
        important_memories = [m for m in self.hippocampus['short_term_memory'] 
                            if m.get('importance', 0) > 0.5]
        self.hippocampus['long_term_memory'].extend(important_memories)
        
        # Reset drives
        self.hypothalamus['sleep_drive'] = 0.0
        self.brain_stem['alertness_level'] = max(0.5, self.brain_stem['alertness_level'])
        
        # Synaptic homeostasis
        self.neural_network['synaptic_weights'] *= 0.95
        
        return f"Slept for {duration} hours. Memory consolidated, systems restored."
    
    def get_brain_state(self):
        """Get comprehensive brain state"""
        return {
            'brain_id': self.brain_id,
            'age_cycles': self.age_in_cycles,
            'consciousness_level': self.consciousness['awareness_level'],
            'current_emotion': self.amygdala['current_emotion'],
            'neurotransmitters': self.neurotransmitters,
            'active_goals': self.prefrontal_cortex['goals'],
            'memory_count': {
                'short_term': len(self.hippocampus['short_term_memory']),
                'long_term': len(self.hippocampus['long_term_memory'])
            },
            'skills': list(self.cerebellum['motor_skills'].keys()),
            'habits': len(self.basal_ganglia['habits']),
            'homeostasis': self.hypothalamus,
            'total_experiences': self.total_experiences
        }
    
    def save_to_file(self):
        """Save brain state to physical file"""
        with open(self.filepath, 'wb') as f:
            pickle.dump(self.__dict__, f)
        
        # Also save JSON summary
        summary = self.get_brain_state()
        json_path = f"{self.brain_id}_summary.json"
        with open(json_path, 'w') as f:
            json.dump(summary, f, indent=2, default=str)
        
        print(f"Brain saved to {self.filepath} and {json_path}")
    
    @classmethod
    def load_from_file(cls, brain_id="blank_brain"):
        """Load brain from physical file"""
        filepath = f"{brain_id}_state.pkl"
        if os.path.exists(filepath):
            brain = cls(brain_id)
            with open(filepath, 'rb') as f:
                brain.__dict__.update(pickle.load(f))
            print(f"Brain loaded from {filepath}")
            return brain
        else:
            print(f"No saved brain found. Creating new brain.")
            return cls(brain_id)


# CREATE BLANK BRAIN
if __name__ == "__main__":
    print("=" * 80)
    print("CREATING BLANK ARTIFICIAL BRAIN")
    print("=" * 80)
    
    # Get brain ID
    brain_id = input("\nEnter Brain ID (default: blank_brain): ").strip()
    if not brain_id:
        brain_id = "blank_brain"
    
    print(f"\nCreating blank brain: {brain_id}")
    print("Status: Initializing with ZERO knowledge, ZERO features, ZERO properties...")
    
    # Create blank brain
    brain = BlankArtificialBrain(brain_id)
    
    print("\n" + "-" * 80)
    print("BLANK BRAIN SPECIFICATIONS")
    print("-" * 80)
    print(f"✓ Brain ID: {brain.brain_id}")
    print(f"✓ Creation Time: {brain.creation_time}")
    print(f"✓ Age: {brain.age_in_cycles} cycles")
    print(f"✓ Total Experiences: {brain.total_experiences}")
    
    print("\n" + "-" * 80)
    print("VERIFICATION - ALL COMPONENTS EMPTY")
    print("-" * 80)
    
    checks = [
        ("Short-term Memories", len(brain.hippocampus['short_term_memory'])),
        ("Long-term Memories", len(brain.hippocampus['long_term_memory'])),
        ("Episodic Memories", len(brain.hippocampus['episodic_memory'])),
        ("Spatial Memory Locations", len(brain.hippocampus['spatial_memory'])),
        ("Skills Learned", len(brain.cerebellum['motor_skills'])),
        ("Habits Formed", len(brain.basal_ganglia['habits'])),
        ("Decisions Made", len(brain.cortex['frontal_lobe']['decision_making'])),
        ("Problems Solved", len(brain.cortex['frontal_lobe']['problem_solving'])),
        ("Visual Inputs", len(brain.cortex['occipital_lobe']['visual_processing'])),
        ("Auditory Inputs", len(brain.cortex['temporal_lobe']['auditory_processing'])),
        ("Language Items", len(brain.cortex['temporal_lobe']['language_comprehension'])),
        ("Emotional Memories", len(brain.amygdala['emotional_memories'])),
        ("Personality Traits", len(brain.cortex['frontal_lobe']['personality_traits'])),
        ("Active Thoughts", len(brain.consciousness['current_thoughts'])),
        ("Active Goals", len(brain.prefrontal_cortex['goals'])),
    ]
    
    all_empty = True
    for label, count in checks:
        status = "✓ EMPTY" if count == 0 else f"✗ HAS {count} ITEMS"
        if count != 0:
            all_empty = False
        print(f"  {label:<30} {status}")
    
    print("\n" + "-" * 80)
    print("BASELINE VALUES")
    print("-" * 80)
    print(f"  Consciousness Level: {brain.consciousness['awareness_level']}")
    print(f"  Self Awareness: {brain.consciousness['self_awareness']}")
    print(f"  Current Emotion: {brain.amygdala['current_emotion']}")
    print(f"  Emotion Intensity: {brain.amygdala['emotion_intensity']}")
    print(f"  Alertness: {brain.brain_stem['alertness_level']}")
    print(f"  Balance Control: {brain.cerebellum['balance_control']}")
    print(f"  Neural Plasticity: {brain.neural_network['plasticity_rate']}")
    
    print("\n  Neurotransmitters (All at baseline 0.0):")
    for nt, level in brain.neurotransmitters.items():
        print(f"    {nt.capitalize():<18} {level:.2f}")
    
    print("\n  Homeostasis:")
    print(f"    Hunger: {brain.hypothalamus['hunger']:.2f}")
    print(f"    Thirst: {brain.hypothalamus['thirst']:.2f}")
    print(f"    Sleep Drive: {brain.hypothalamus['sleep_drive']:.2f}")
    
    # Save brain
    print("\n" + "-" * 80)
    print("SAVING BLANK BRAIN")
    print("-" * 80)
    brain.save_to_file()
    
    print("\n" + "=" * 80)
    if all_empty:
        print("✅ SUCCESS: COMPLETELY BLANK BRAIN CREATED")
    else:
        print("⚠️  WARNING: Some components may have data")
    print("=" * 80)
    
    print(f"\nFiles created:")
    print(f"  • {brain.filepath}")
    print(f"  • {brain.brain_id}_summary.json")
    
    print("\nThis brain has:")
    print("  ✓ All brain components present")
    print("  ✓ ZERO memories")
    print("  ✓ ZERO skills")
    print("  ✓ ZERO knowledge")
    print("  ✓ ZERO habits")
    print("  ✓ ZERO personality traits")
    print("  ✓ ZERO experiences")
    print("  ✓ ZERO consciousness")
    print("  ✓ Baseline neurotransmitters (0.0)")
    print("  ✓ Ready to learn from scratch!")
    
    print("\n" + "=" * 80)