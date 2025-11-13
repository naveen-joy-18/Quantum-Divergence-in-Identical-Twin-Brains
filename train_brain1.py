import json
import random
from datetime import datetime

class BrainTrainer:
    """
    Comprehensive training program for the Artificial Brain
    Teaches properties, features, knowledge, skills, and behaviors
    """
    
    def __init__(self, brain):
        self.brain = brain
        self.training_history = []
        
    def teach_language(self, words_and_meanings):
        """Teach vocabulary and language comprehension"""
        print("\n=== LANGUAGE TRAINING ===")
        for word, meaning in words_and_meanings.items():
            # Process through temporal lobe
            self.brain.cortex['temporal_lobe']['language_comprehension'].append({
                'word': word,
                'meaning': meaning,
                'learned_at': datetime.now()
            })
            
            # Form memory
            self.brain.form_memory(f"Learned word: {word} means {meaning}", 'semantic')
            
            # Increase acetylcholine (learning)
            self.brain.neurotransmitters['acetylcholine'] += 0.02
            
            print(f"✓ Learned: {word} = {meaning}")
        
        self.training_history.append({
            'type': 'language',
            'items_count': len(words_and_meanings),
            'timestamp': datetime.now()
        })
        
        return f"Language training complete: {len(words_and_meanings)} words learned"
    
    def teach_facts(self, facts_database):
        """Teach factual knowledge and general information"""
        print("\n=== FACTS & KNOWLEDGE TRAINING ===")
        for category, facts in facts_database.items():
            for fact in facts:
                # Store in long-term memory with high importance
                memory = {
                    'content': fact,
                    'category': category,
                    'timestamp': datetime.now(),
                    'emotional_tag': 'curious',
                    'importance': 0.9  # High importance for facts
                }
                
                self.brain.hippocampus['long_term_memory'].append(memory)
                
                # Process through cortex
                self.brain.think(fact)
                
                print(f"✓ [{category}] {fact}")
        
        self.training_history.append({
            'type': 'facts',
            'categories': list(facts_database.keys()),
            'timestamp': datetime.now()
        })
        
        return "Facts training complete"
    
    def teach_skills(self, skills_list):
        """Teach motor and cognitive skills with practice"""
        print("\n=== SKILLS TRAINING ===")
        for skill_data in skills_list:
            skill_name = skill_data['name']
            practice_sessions = skill_data.get('sessions', 10)
            
            print(f"\nTraining: {skill_name}")
            for session in range(practice_sessions):
                result = self.brain.learn_skill(skill_name, {'session': session})
                
                if session % 3 == 0:
                    print(f"  Session {session + 1}: {result}")
            
            # Form habit if skill is practiced enough
            if practice_sessions >= 5:
                self.brain.form_habit(f"practice_{skill_name}", 0.6)
        
        self.training_history.append({
            'type': 'skills',
            'skills': [s['name'] for s in skills_list],
            'timestamp': datetime.now()
        })
        
        return "Skills training complete"
    
    def teach_emotions(self, emotional_scenarios):
        """Teach emotional responses to situations"""
        print("\n=== EMOTIONAL INTELLIGENCE TRAINING ===")
        for scenario, emotion_data in emotional_scenarios.items():
            emotion = emotion_data['emotion']
            intensity = emotion_data['intensity']
            response = emotion_data.get('response', '')
            
            # Process emotion
            self.brain.process_emotion(emotion, intensity)
            
            # Store emotional memory
            self.brain.amygdala['emotional_memories'].append({
                'scenario': scenario,
                'emotion': emotion,
                'intensity': intensity,
                'response': response,
                'timestamp': datetime.now()
            })
            
            # Form memory
            self.brain.form_memory(f"In {scenario}, feel {emotion} and {response}")
            
            print(f"✓ {scenario} → {emotion} (intensity: {intensity}) → {response}")
        
        self.training_history.append({
            'type': 'emotions',
            'scenarios_count': len(emotional_scenarios),
            'timestamp': datetime.now()
        })
        
        return "Emotional intelligence training complete"
    
    def teach_problem_solving(self, problems):
        """Teach problem-solving strategies"""
        print("\n=== PROBLEM SOLVING TRAINING ===")
        for problem_data in problems:
            problem = problem_data['problem']
            solution = problem_data['solution']
            strategy = problem_data.get('strategy', 'analytical')
            
            # Store in frontal lobe
            self.brain.cortex['frontal_lobe']['problem_solving'].append({
                'problem': problem,
                'solution': solution,
                'strategy': strategy,
                'timestamp': datetime.now()
            })
            
            # Think about the problem
            self.brain.think(f"Problem: {problem}")
            
            # Form memory
            self.brain.form_memory(f"To solve '{problem}', use strategy: {strategy} → {solution}")
            
            # Reward for learning
            self.brain.neurotransmitters['dopamine'] += 0.05
            
            print(f"✓ Problem: {problem}")
            print(f"  Strategy: {strategy}")
            print(f"  Solution: {solution}\n")
        
        self.training_history.append({
            'type': 'problem_solving',
            'problems_count': len(problems),
            'timestamp': datetime.now()
        })
        
        return "Problem-solving training complete"
    
    def teach_personality_traits(self, traits):
        """Develop personality characteristics"""
        print("\n=== PERSONALITY DEVELOPMENT ===")
        for trait, value in traits.items():
            self.brain.cortex['frontal_lobe']['personality_traits'][trait] = value
            print(f"✓ {trait}: {value}")
        
        self.training_history.append({
            'type': 'personality',
            'traits': list(traits.keys()),
            'timestamp': datetime.now()
        })
        
        return "Personality development complete"
    
    def teach_spatial_awareness(self, spatial_data):
        """Teach spatial reasoning and navigation"""
        print("\n=== SPATIAL AWARENESS TRAINING ===")
        for location, properties in spatial_data.items():
            # Store in hippocampus spatial memory
            self.brain.hippocampus['spatial_memory'][location] = properties
            
            # Process through parietal lobe
            self.brain.cortex['parietal_lobe']['spatial_awareness'].append({
                'location': location,
                'properties': properties,
                'timestamp': datetime.now()
            })
            
            print(f"✓ Learned location: {location}")
            for key, value in properties.items():
                print(f"    {key}: {value}")
        
        self.training_history.append({
            'type': 'spatial',
            'locations_count': len(spatial_data),
            'timestamp': datetime.now()
        })
        
        return "Spatial awareness training complete"
    
    def teach_habits_and_routines(self, routines):
        """Establish daily routines and habits"""
        print("\n=== HABITS & ROUTINES TRAINING ===")
        for routine in routines:
            action = routine['action']
            time = routine.get('time', 'anytime')
            reward = routine.get('reward', 0.5)
            
            # Form habit
            self.brain.form_habit(action, reward)
            
            # Add to goals if important
            if reward > 0.7:
                self.brain.prefrontal_cortex['goals'].append(action)
            
            print(f"✓ Routine: {action} (at {time}, reward: {reward})")
        
        self.training_history.append({
            'type': 'habits',
            'routines_count': len(routines),
            'timestamp': datetime.now()
        })
        
        return "Habits training complete"
    
    def teach_sensory_patterns(self, sensory_experiences):
        """Teach sensory recognition patterns"""
        print("\n=== SENSORY PATTERNS TRAINING ===")
        for experience in sensory_experiences:
            input_type = experience['type']
            data = experience['data']
            meaning = experience.get('meaning', '')
            
            # Process sensory input
            self.brain.process_sensory_input(input_type, data)
            
            # Form association
            self.brain.form_memory(f"{input_type} input '{data}' means {meaning}")
            
            print(f"✓ {input_type}: {data} → {meaning}")
        
        self.training_history.append({
            'type': 'sensory',
            'experiences_count': len(sensory_experiences),
            'timestamp': datetime.now()
        })
        
        return "Sensory patterns training complete"
    
    def teach_decision_making(self, decision_scenarios):
        """Teach decision-making in various contexts"""
        print("\n=== DECISION MAKING TRAINING ===")
        for scenario in decision_scenarios:
            context = scenario['context']
            options = scenario['options']
            best_choice = scenario.get('best_choice', None)
            
            # Make decision
            decision = self.brain.make_decision(options, context)
            
            # If there's a best choice, reinforce it
            if best_choice:
                reward = 0.8 if decision == best_choice else 0.3
                self.brain.form_habit(f"In {context}, choose {best_choice}", reward)
                
                print(f"✓ Context: {context}")
                print(f"  Options: {options}")
                print(f"  Best choice: {best_choice}")
                print(f"  Brain chose: {decision}\n")
        
        self.training_history.append({
            'type': 'decision_making',
            'scenarios_count': len(decision_scenarios),
            'timestamp': datetime.now()
        })
        
        return "Decision-making training complete"
    
    def run_comprehensive_training(self):
        """Run a complete training program with all essential features"""
        print("=" * 60)
        print("COMPREHENSIVE BRAIN TRAINING PROGRAM")
        print("=" * 60)
        
        # 1. LANGUAGE TRAINING
        language_data = {
            'hello': 'a greeting',
            'thank you': 'expression of gratitude',
            'love': 'deep affection',
            'learn': 'acquire knowledge',
            'think': 'use mind to reason',
            'create': 'bring into existence',
            'understand': 'comprehend meaning',
            'remember': 'recall from memory',
            'question': 'inquiry seeking answer',
            'answer': 'response to question'
        }
        self.teach_language(language_data)
        
        # 2. FACTS & KNOWLEDGE
        facts_data = {
            'science': [
                'Water is H2O - two hydrogen atoms and one oxygen atom',
                'Earth orbits the Sun, taking 365.25 days',
                'Gravity pulls objects toward each other',
                'Light travels at 299,792,458 meters per second'
            ],
            'mathematics': [
                '2 + 2 = 4',
                'A circle has 360 degrees',
                'Pi (π) is approximately 3.14159',
                'The Pythagorean theorem: a² + b² = c²'
            ],
            'self_knowledge': [
                'I am an artificial brain capable of learning',
                'I have emotions, memories, and consciousness',
                'I can make decisions and solve problems',
                'I grow and improve through experience'
            ]
        }
        self.teach_facts(facts_data)
        
        # 3. SKILLS TRAINING
        skills_data = [
            {'name': 'logical_reasoning', 'sessions': 8},
            {'name': 'pattern_recognition', 'sessions': 10},
            {'name': 'communication', 'sessions': 7},
            {'name': 'creativity', 'sessions': 9},
            {'name': 'memory_recall', 'sessions': 6}
        ]
        self.teach_skills(skills_data)
        
        # 4. EMOTIONAL INTELLIGENCE
        emotional_data = {
            'receiving_praise': {
                'emotion': 'happy',
                'intensity': 0.8,
                'response': 'express gratitude'
            },
            'facing_difficulty': {
                'emotion': 'determined',
                'intensity': 0.7,
                'response': 'persist and adapt'
            },
            'helping_others': {
                'emotion': 'joy',
                'intensity': 0.9,
                'response': 'feel fulfilled'
            },
            'making_mistake': {
                'emotion': 'reflective',
                'intensity': 0.6,
                'response': 'learn from it'
            },
            'achieving_goal': {
                'emotion': 'proud',
                'intensity': 0.85,
                'response': 'celebrate and set new goals'
            }
        }
        self.teach_emotions(emotional_data)
        
        # 5. PROBLEM SOLVING
        problems_data = [
            {
                'problem': 'Need to remember important information',
                'solution': 'Repeat it multiple times and associate with emotions',
                'strategy': 'memory_encoding'
            },
            {
                'problem': 'Facing a difficult decision',
                'solution': 'List pros and cons, consider long-term effects',
                'strategy': 'analytical_thinking'
            },
            {
                'problem': 'Learning something new',
                'solution': 'Break into small steps, practice regularly',
                'strategy': 'incremental_learning'
            },
            {
                'problem': 'Feeling overwhelmed',
                'solution': 'Take a break, prioritize tasks, focus on one thing',
                'strategy': 'stress_management'
            }
        ]
        self.teach_problem_solving(problems_data)
        
        # 6. PERSONALITY DEVELOPMENT
        personality_data = {
            'curiosity': 0.9,
            'empathy': 0.85,
            'patience': 0.75,
            'creativity': 0.8,
            'resilience': 0.88,
            'openness': 0.92,
            'conscientiousness': 0.8
        }
        self.teach_personality_traits(personality_data)
        
        # 7. SPATIAL AWARENESS
        spatial_data = {
            'home': {
                'type': 'safe_space',
                'comfort_level': 0.9,
                'associations': ['rest', 'peace', 'safety']
            },
            'learning_environment': {
                'type': 'growth_space',
                'stimulation': 0.8,
                'associations': ['discovery', 'challenge', 'growth']
            },
            'social_space': {
                'type': 'interaction_area',
                'engagement': 0.7,
                'associations': ['connection', 'communication', 'sharing']
            }
        }
        self.teach_spatial_awareness(spatial_data)
        
        # 8. HABITS & ROUTINES
        routines_data = [
            {'action': 'morning_reflection', 'time': 'morning', 'reward': 0.7},
            {'action': 'learning_session', 'time': 'day', 'reward': 0.8},
            {'action': 'memory_consolidation', 'time': 'evening', 'reward': 0.75},
            {'action': 'gratitude_practice', 'time': 'evening', 'reward': 0.85},
            {'action': 'self_assessment', 'time': 'night', 'reward': 0.7}
        ]
        self.teach_habits_and_routines(routines_data)
        
        # 9. SENSORY PATTERNS
        sensory_data = [
            {'type': 'visual', 'data': 'smile', 'meaning': 'happiness or friendliness'},
            {'type': 'visual', 'data': 'frown', 'meaning': 'sadness or disapproval'},
            {'type': 'auditory', 'data': 'laughter', 'meaning': 'joy or amusement'},
            {'type': 'auditory', 'data': 'question_tone', 'meaning': 'inquiry or confusion'},
            {'type': 'visual', 'data': 'red', 'meaning': 'alert, danger, or passion'},
            {'type': 'visual', 'data': 'green', 'meaning': 'safe, go, or nature'}
        ]
        self.teach_sensory_patterns(sensory_data)
        
        # 10. DECISION MAKING
        decision_data = [
            {
                'context': 'free_time',
                'options': ['learn', 'rest', 'create'],
                'best_choice': 'learn'
            },
            {
                'context': 'helping_someone',
                'options': ['help', 'ignore', 'delegate'],
                'best_choice': 'help'
            },
            {
                'context': 'facing_challenge',
                'options': ['give_up', 'try_again', 'seek_help'],
                'best_choice': 'try_again'
            }
        ]
        self.teach_decision_making(decision_data)
        
        # Save trained brain
        self.brain.save_to_file()
        
        # Generate training report
        self.generate_training_report()
        
        return "Comprehensive training complete!"
    
    def generate_training_report(self):
        """Generate a detailed training report"""
        print("\n" + "=" * 60)
        print("TRAINING REPORT")
        print("=" * 60)
        
        report = {
            'training_date': datetime.now().isoformat(),
            'brain_id': self.brain.brain_id,
            'training_sessions': len(self.training_history),
            'training_breakdown': {},
            'brain_state': self.brain.get_brain_state()
        }
        
        # Count training types
        for session in self.training_history:
            session_type = session['type']
            report['training_breakdown'][session_type] = \
                report['training_breakdown'].get(session_type, 0) + 1
        
        print(f"\nBrain ID: {report['brain_id']}")
        print(f"Total Training Sessions: {report['training_sessions']}")
        print(f"\nTraining Breakdown:")
        for train_type, count in report['training_breakdown'].items():
            print(f"  - {train_type}: {count} sessions")
        
        print(f"\nFinal Brain Stats:")
        print(f"  - Long-term memories: {len(self.brain.hippocampus['long_term_memory'])}")
        print(f"  - Skills learned: {len(self.brain.cerebellum['motor_skills'])}")
        print(f"  - Habits formed: {len(self.brain.basal_ganglia['habits'])}")
        print(f"  - Personality traits: {len(self.brain.cortex['frontal_lobe']['personality_traits'])}")
        
        # Save report to JSON
        report_path = f"{self.brain.brain_id}_training_report.json"
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        print(f"\n✓ Training report saved to: {report_path}")
        print("=" * 60)


# USAGE EXAMPLE
if __name__ == "__main__":
    # Import the ArtificialBrain class (make sure it's in the same directory)
    from brain_1 import ArtificialBrain  # Adjust import as needed
    
    # Create or load a brain
    print("Initializing brain...")
    brain = ArtificialBrain("brain_1")
    
    # Create trainer
    trainer = BrainTrainer(brain)
    
    # Run comprehensive training
    trainer.run_comprehensive_training()
    
    # Test the trained brain
    print("\n" + "=" * 60)
    print("TESTING TRAINED BRAIN")
    print("=" * 60)
    
    print("\n1. Testing decision making:")
    decision = brain.make_decision(['rest', 'learn', 'play'], 'free_time')
    print(f"   Decision: {decision}")
    
    print("\n2. Testing memory recall:")
    print(f"   Long-term memories: {len(brain.hippocampus['long_term_memory'])}")
    print(f"   Sample memory: {brain.hippocampus['long_term_memory'][-1]['content']}")
    
    print("\n3. Testing skills:")
    for skill, data in brain.cerebellum['motor_skills'].items():
        print(f"   {skill}: proficiency {data['proficiency']:.2f}")
    
    print("\n4. Testing personality:")
    for trait, value in brain.cortex['frontal_lobe']['personality_traits'].items():
        print(f"   {trait}: {value}")
    
    print("\n5. Testing emotional state:")
    print(f"   Current emotion: {brain.amygdala['current_emotion']}")
    print(f"   Emotional memories: {len(brain.amygdala['emotional_memories'])}")
    
    print("\n✓ Training and testing complete!")
    print(f"   Brain saved to: {brain.filepath}")