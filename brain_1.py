import json
import pickle
import numpy as np
from datetime import datetime
from collections import deque
import random
import os

class ArtificialBrain:
    """
    Complete artificial brain simulation with major brain components
    """
    
    def __init__(self, brain_id="brain_001"):
        self.brain_id = brain_id
        self.filepath = f"{brain_id}_state.pkl"
        
        # CEREBRAL CORTEX - Higher cognitive functions
        self.cortex = {
            'frontal_lobe': {
                'decision_making': [],
                'planning': [],
                'problem_solving': [],
                'personality_traits': {'openness': 0.5, 'conscientiousness': 0.5}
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
        
        # HIPPOCAMPUS - Memory formation and retrieval
        self.hippocampus = {
            'short_term_memory': deque(maxlen=20),
            'long_term_memory': [],
            'spatial_memory': {},
            'episodic_memory': []
        }
        
        # AMYGDALA - Emotions and emotional memory
        self.amygdala = {
            'current_emotion': 'neutral',
            'emotion_intensity': 0.0,
            'emotional_memories': [],
            'fear_responses': [],
            'pleasure_responses': []
        }
        
        # CEREBELLUM - Motor control and coordination
        self.cerebellum = {
            'motor_skills': {},
            'balance_control': 0.5,
            'learned_movements': []
        }
        
        # THALAMUS - Sensory relay station
        self.thalamus = {
            'sensory_input_buffer': deque(maxlen=10),
            'motor_output_buffer': deque(maxlen=10)
        }
        
        # HYPOTHALAMUS - Homeostasis and drives
        self.hypothalamus = {
            'hunger': 0.0,
            'thirst': 0.0,
            'sleep_drive': 0.0,
            'temperature_regulation': 37.0,
            'circadian_rhythm': 0
        }
        
        # BASAL GANGLIA - Action selection and habits
        self.basal_ganglia = {
            'habits': [],
            'action_selection': [],
            'reward_history': []
        }
        
        # BRAIN STEM - Basic life functions
        self.brain_stem = {
            'breathing_rate': 15,
            'heart_rate': 70,
            'alertness_level': 0.8,
            'reflexes': []
        }
        
        # PREFRONTAL CORTEX - Executive functions
        self.prefrontal_cortex = {
            'working_memory': deque(maxlen=7),
            'attention_focus': None,
            'goals': [],
            'impulse_control': 0.7
        }
        
        # NEURAL NETWORK - Simplified neural connections
        self.neural_network = {
            'synaptic_weights': np.random.rand(100, 100) * 0.1,
            'neural_pathways': {},
            'plasticity_rate': 0.01
        }
        
        # NEUROTRANSMITTERS
        self.neurotransmitters = {
            'dopamine': 0.5,  # Reward, motivation
            'serotonin': 0.5,  # Mood, wellbeing
            'norepinephrine': 0.5,  # Alertness, arousal
            'acetylcholine': 0.5,  # Learning, attention
            'gaba': 0.5,  # Inhibition, calm
            'glutamate': 0.5  # Excitation, learning
        }
        
        # CONSCIOUSNESS STATE
        self.consciousness = {
            'awareness_level': 0.8,
            'self_awareness': True,
            'current_thoughts': [],
            'attention_span': 10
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
                score *= 0.5  # More conservative
            elif self.amygdala['current_emotion'] == 'happy':
                score *= 1.2  # More optimistic
            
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
        
        return f"Thinking about: {topic}"
    
    def sleep(self, duration=8):
        """Sleep cycle for memory consolidation"""
        # Memory consolidation
        important_memories = [m for m in self.hippocampus['short_term_memory'] 
                            if m.get('importance', 0) > 0.5]
        self.hippocampus['long_term_memory'].extend(important_memories)
        
        # Reset drives
        self.hypothalamus['sleep_drive'] = 0.0
        self.brain_stem['alertness_level'] = 1.0
        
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
            'homeostasis': self.hypothalamus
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
    def load_from_file(cls, brain_id="brain_001"):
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
    
    def simulate_day(self):
        """Simulate one day of brain activity"""
        self.age_in_cycles += 1
        
        print(f"\n=== Day {self.age_in_cycles} Simulation ===")
        
        # Morning - wake up
        self.brain_stem['alertness_level'] = 0.9
        self.process_emotion('calm', 0.5)
        
        # Experience something
        self.process_sensory_input('visual', 'sunrise')
        self.think("what to do today")
        
        # Make decision
        decision = self.make_decision(['work', 'exercise', 'learn'], 'morning_routine')
        print(f"Decision: {decision}")
        
        # Learn something
        self.learn_skill('problem_solving', {'difficulty': 0.5})
        
        # Form memory
        self.form_memory(f"Decided to {decision} this morning")
        
        # Regulate homeostasis
        self.regulate_homeostasis()
        
        # Form habit
        self.form_habit(decision, 0.7)
        
        # Evening - sleep
        self.sleep(8)
        
        # Save state
        self.save_to_file()
        
        return self.get_brain_state()


# DEMO USAGE
if __name__ == "__main__":
    print("Creating Artificial Brain...")
    brain = ArtificialBrain("brain_1")
    
    # Simulate experiences
    brain.process_sensory_input('visual', 'beautiful landscape')
    brain.process_emotion('happy', 0.8)
    brain.form_memory('Saw a beautiful sunset')
    brain.think('nature and beauty')
    
    # Make a decision
    decision = brain.make_decision(['stay', 'explore', 'rest'], 'evening_choice')
    print(f"\nDecision made: {decision}")
    
    # Learn a skill
    for i in range(5):
        result = brain.learn_skill('painting', {'practice': i})
        print(result)
    
    # Form habits
    brain.form_habit('morning_meditation', 0.8)
    brain.form_habit('evening_reading', 0.7)
    
    # Simulate multiple days
    for day in range(3):
        brain.simulate_day()
    
    # Display final brain state
    print("\n=== Final Brain State ===")
    state = brain.get_brain_state()
    for key, value in state.items():
        print(f"{key}: {value}")
    
    print("\n Brain files created successfully!")
    print(f"- {brain.filepath} (complete brain state)")
    print(f"- {brain.brain_id}_summary.json (readable summary)")