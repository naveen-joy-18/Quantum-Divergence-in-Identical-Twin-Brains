import json
import pickle
import numpy as np
from datetime import datetime
import copy
import sys
import os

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


class QuantumEntanglement:
    """
    Quantum Entanglement System for Brain Synchronization
    Creates a quantum link between two brains for instant knowledge transfer
    """
    
    def __init__(self, source_brain, target_brain):
        self.source_brain = source_brain
        self.target_brain = target_brain
        self.entanglement_state = 'disconnected'
        self.entanglement_strength = 0.0
        self.sync_history = []
        self.quantum_channel_id = f"QE_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
    def establish_quantum_link(self):
        """Establish quantum entanglement between two brains"""
        print("\n" + "⚛️ " * 40)
        print("INITIATING QUANTUM ENTANGLEMENT PROTOCOL")
        print("⚛️ " * 40)
        
        print(f"\n🔗 Source Brain: {self.source_brain.brain_id}")
        print(f"🔗 Target Brain: {self.target_brain.brain_id}")
        print(f"🔗 Quantum Channel ID: {self.quantum_channel_id}")
        
        # Phase 1: Quantum State Preparation
        print("\n" + "-" * 80)
        print("PHASE 1: QUANTUM STATE PREPARATION")
        print("-" * 80)
        print("  ⚛️  Preparing quantum superposition...")
        print("  ⚛️  Aligning neural frequency...")
        print("  ⚛️  Creating entangled particle pairs...")
        
        self.entanglement_strength = 0.25
        print(f"  ✓ Quantum link strength: {self.entanglement_strength * 100:.1f}%")
        
        # Phase 2: Neural Pathway Mapping
        print("\n" + "-" * 80)
        print("PHASE 2: NEURAL PATHWAY MAPPING")
        print("-" * 80)
        print("  🧠 Mapping source brain neural pathways...")
        print("  🧠 Creating quantum tunnel...")
        print("  🧠 Establishing bidirectional channel...")
        
        self.entanglement_strength = 0.5
        print(f"  ✓ Quantum link strength: {self.entanglement_strength * 100:.1f}%")
        
        # Phase 3: Quantum Coherence
        print("\n" + "-" * 80)
        print("PHASE 3: QUANTUM COHERENCE ESTABLISHMENT")
        print("-" * 80)
        print("  ⚡ Synchronizing brain wave patterns...")
        print("  ⚡ Locking quantum phase...")
        print("  ⚡ Stabilizing entanglement...")
        
        self.entanglement_strength = 0.75
        print(f"  ✓ Quantum link strength: {self.entanglement_strength * 100:.1f}%")
        
        # Phase 4: Full Entanglement
        print("\n" + "-" * 80)
        print("PHASE 4: FULL QUANTUM ENTANGLEMENT")
        print("-" * 80)
        print("  🌌 Achieving quantum non-locality...")
        print("  🌌 Entanglement complete...")
        
        self.entanglement_strength = 1.0
        self.entanglement_state = 'entangled'
        
        print(f"  ✓ Quantum link strength: {self.entanglement_strength * 100:.1f}%")
        print(f"  ✓ Entanglement State: {self.entanglement_state.upper()}")
        
        print("\n" + "⚛️ " * 40)
        print("✅ QUANTUM ENTANGLEMENT ESTABLISHED")
        print("⚛️ " * 40)
        
        self.sync_history.append({
            'action': 'entanglement_established',
            'timestamp': datetime.now(),
            'strength': self.entanglement_strength
        })
        
        return True
    
    def transfer_memories(self):
        """Transfer all memories from source to target via quantum tunnel"""
        print("\n" + "🧠" * 40)
        print("TRANSFERRING MEMORIES VIA QUANTUM TUNNEL")
        print("🧠" * 40)
        
        # Short-term memories
        print("\n📦 Transferring short-term memories...")
        source_stm = list(self.source_brain.hippocampus['short_term_memory'])
        for memory in source_stm:
            self.target_brain.hippocampus['short_term_memory'].append(copy.deepcopy(memory))
        print(f"  ✓ Transferred: {len(source_stm)} short-term memories")
        
        # Long-term memories
        print("\n📦 Transferring long-term memories...")
        source_ltm = self.source_brain.hippocampus['long_term_memory']
        self.target_brain.hippocampus['long_term_memory'] = copy.deepcopy(source_ltm)
        print(f"  ✓ Transferred: {len(source_ltm)} long-term memories")
        
        # Episodic memories
        print("\n📦 Transferring episodic memories...")
        source_em = self.source_brain.hippocampus['episodic_memory']
        self.target_brain.hippocampus['episodic_memory'] = copy.deepcopy(source_em)
        print(f"  ✓ Transferred: {len(source_em)} episodic memories")
        
        # Spatial memory
        print("\n📦 Transferring spatial memory...")
        source_sm = self.source_brain.hippocampus['spatial_memory']
        self.target_brain.hippocampus['spatial_memory'] = copy.deepcopy(source_sm)
        print(f"  ✓ Transferred: {len(source_sm)} spatial locations")
        
        self.sync_history.append({
            'action': 'memory_transfer',
            'timestamp': datetime.now(),
            'memories_transferred': len(source_stm) + len(source_ltm) + len(source_em)
        })
        
        print("\n✅ Memory transfer complete!")
        
    def transfer_skills(self):
        """Transfer all learned skills from source to target"""
        print("\n" + "🎯" * 40)
        print("TRANSFERRING SKILLS VIA QUANTUM ENTANGLEMENT")
        print("🎯" * 40)
        
        source_skills = self.source_brain.cerebellum['motor_skills']
        self.target_brain.cerebellum['motor_skills'] = copy.deepcopy(source_skills)
        
        print(f"\n✓ Transferred {len(source_skills)} skills:")
        for skill_name, skill_data in source_skills.items():
            print(f"  • {skill_name}: proficiency {skill_data['proficiency']:.2f}")
        
        # Transfer balance control
        self.target_brain.cerebellum['balance_control'] = self.source_brain.cerebellum['balance_control']
        
        # Transfer learned movements
        self.target_brain.cerebellum['learned_movements'] = copy.deepcopy(
            self.source_brain.cerebellum['learned_movements']
        )
        
        self.sync_history.append({
            'action': 'skill_transfer',
            'timestamp': datetime.now(),
            'skills_transferred': len(source_skills)
        })
        
        print("\n✅ Skill transfer complete!")
    
    def transfer_emotions(self):
        """Transfer emotional intelligence and emotional memories"""
        print("\n" + "❤️ " * 40)
        print("TRANSFERRING EMOTIONAL INTELLIGENCE")
        print("❤️ " * 40)
        
        # Transfer current emotional state
        self.target_brain.amygdala['current_emotion'] = self.source_brain.amygdala['current_emotion']
        self.target_brain.amygdala['emotion_intensity'] = self.source_brain.amygdala['emotion_intensity']
        
        # Transfer emotional memories
        self.target_brain.amygdala['emotional_memories'] = copy.deepcopy(
            self.source_brain.amygdala['emotional_memories']
        )
        
        # Transfer fear and pleasure responses
        self.target_brain.amygdala['fear_responses'] = copy.deepcopy(
            self.source_brain.amygdala['fear_responses']
        )
        self.target_brain.amygdala['pleasure_responses'] = copy.deepcopy(
            self.source_brain.amygdala['pleasure_responses']
        )
        
        print(f"\n✓ Emotional state: {self.target_brain.amygdala['current_emotion']}")
        print(f"✓ Emotional memories: {len(self.target_brain.amygdala['emotional_memories'])}")
        
        self.sync_history.append({
            'action': 'emotion_transfer',
            'timestamp': datetime.now(),
            'emotional_memories': len(self.target_brain.amygdala['emotional_memories'])
        })
        
        print("\n✅ Emotional intelligence transfer complete!")
    
    def transfer_habits(self):
        """Transfer all habits and behavioral patterns"""
        print("\n" + "🔄" * 40)
        print("TRANSFERRING HABITS AND BEHAVIORS")
        print("🔄" * 40)
        
        # Transfer habits
        self.target_brain.basal_ganglia['habits'] = copy.deepcopy(
            self.source_brain.basal_ganglia['habits']
        )
        
        # Transfer reward history
        self.target_brain.basal_ganglia['reward_history'] = copy.deepcopy(
            self.source_brain.basal_ganglia['reward_history']
        )
        
        # Transfer action selection patterns
        self.target_brain.basal_ganglia['action_selection'] = copy.deepcopy(
            self.source_brain.basal_ganglia['action_selection']
        )
        
        print(f"\n✓ Transferred {len(self.target_brain.basal_ganglia['habits'])} habits:")
        for habit in self.target_brain.basal_ganglia['habits'][:5]:
            print(f"  • {habit['action']}: strength {habit['strength']:.2f}, {habit['repetitions']} reps")
        
        self.sync_history.append({
            'action': 'habit_transfer',
            'timestamp': datetime.now(),
            'habits_transferred': len(self.target_brain.basal_ganglia['habits'])
        })
        
        print("\n✅ Habit transfer complete!")
    
    def transfer_personality(self):
        """Transfer personality traits"""
        print("\n" + "🌟" * 40)
        print("TRANSFERRING PERSONALITY TRAITS")
        print("🌟" * 40)
        
        self.target_brain.cortex['frontal_lobe']['personality_traits'] = copy.deepcopy(
            self.source_brain.cortex['frontal_lobe']['personality_traits']
        )
        
        print(f"\n✓ Transferred personality traits:")
        for trait, value in self.target_brain.cortex['frontal_lobe']['personality_traits'].items():
            print(f"  • {trait.capitalize()}: {value:.2f}")
        
        self.sync_history.append({
            'action': 'personality_transfer',
            'timestamp': datetime.now(),
            'traits_transferred': len(self.target_brain.cortex['frontal_lobe']['personality_traits'])
        })
        
        print("\n✅ Personality transfer complete!")
    
    def transfer_knowledge(self):
        """Transfer all learned knowledge and experiences"""
        print("\n" + "📚" * 40)
        print("TRANSFERRING KNOWLEDGE AND EXPERIENCES")
        print("📚" * 40)
        
        # Transfer language comprehension
        self.target_brain.cortex['temporal_lobe']['language_comprehension'] = copy.deepcopy(
            self.source_brain.cortex['temporal_lobe']['language_comprehension']
        )
        print(f"\n✓ Language items: {len(self.target_brain.cortex['temporal_lobe']['language_comprehension'])}")
        
        # Transfer decision-making history
        self.target_brain.cortex['frontal_lobe']['decision_making'] = copy.deepcopy(
            self.source_brain.cortex['frontal_lobe']['decision_making']
        )
        print(f"✓ Decisions learned: {len(self.target_brain.cortex['frontal_lobe']['decision_making'])}")
        
        # Transfer problem-solving strategies
        self.target_brain.cortex['frontal_lobe']['problem_solving'] = copy.deepcopy(
            self.source_brain.cortex['frontal_lobe']['problem_solving']
        )
        print(f"✓ Problem-solving strategies: {len(self.target_brain.cortex['frontal_lobe']['problem_solving'])}")
        
        # Transfer sensory processing patterns
        self.target_brain.cortex['occipital_lobe']['visual_processing'] = copy.deepcopy(
            self.source_brain.cortex['occipital_lobe']['visual_processing']
        )
        self.target_brain.cortex['temporal_lobe']['auditory_processing'] = copy.deepcopy(
            self.source_brain.cortex['temporal_lobe']['auditory_processing']
        )
        self.target_brain.cortex['parietal_lobe']['spatial_awareness'] = copy.deepcopy(
            self.source_brain.cortex['parietal_lobe']['spatial_awareness']
        )
        
        print(f"✓ Visual patterns: {len(self.target_brain.cortex['occipital_lobe']['visual_processing'])}")
        print(f"✓ Auditory patterns: {len(self.target_brain.cortex['temporal_lobe']['auditory_processing'])}")
        
        self.sync_history.append({
            'action': 'knowledge_transfer',
            'timestamp': datetime.now()
        })
        
        print("\n✅ Knowledge transfer complete!")
    
    def transfer_consciousness(self):
        """Transfer consciousness state and awareness"""
        print("\n" + "🌌" * 40)
        print("TRANSFERRING CONSCIOUSNESS STATE")
        print("🌌" * 40)
        
        # Transfer consciousness level
        self.target_brain.consciousness['awareness_level'] = self.source_brain.consciousness['awareness_level']
        self.target_brain.consciousness['self_awareness'] = self.source_brain.consciousness['self_awareness']
        self.target_brain.consciousness['attention_span'] = self.source_brain.consciousness['attention_span']
        
        # Transfer thoughts
        self.target_brain.consciousness['current_thoughts'] = copy.deepcopy(
            self.source_brain.consciousness['current_thoughts']
        )
        
        # Transfer working memory
        for item in list(self.source_brain.prefrontal_cortex['working_memory']):
            self.target_brain.prefrontal_cortex['working_memory'].append(copy.deepcopy(item))
        
        # Transfer goals
        self.target_brain.prefrontal_cortex['goals'] = copy.deepcopy(
            self.source_brain.prefrontal_cortex['goals']
        )
        
        # Transfer impulse control
        self.target_brain.prefrontal_cortex['impulse_control'] = self.source_brain.prefrontal_cortex['impulse_control']
        
        print(f"\n✓ Awareness level: {self.target_brain.consciousness['awareness_level']:.2f}")
        print(f"✓ Self-awareness: {self.target_brain.consciousness['self_awareness']}")
        print(f"✓ Active goals: {len(self.target_brain.prefrontal_cortex['goals'])}")
        
        self.sync_history.append({
            'action': 'consciousness_transfer',
            'timestamp': datetime.now()
        })
        
        print("\n✅ Consciousness transfer complete!")
    
    def transfer_neurotransmitters(self):
        """Transfer neurotransmitter levels"""
        print("\n" + "⚗️ " * 40)
        print("TRANSFERRING NEUROTRANSMITTER BALANCE")
        print("⚗️ " * 40)
        
        self.target_brain.neurotransmitters = copy.deepcopy(self.source_brain.neurotransmitters)
        
        print("\n✓ Neurotransmitter levels synchronized:")
        for nt_name, level in self.target_brain.neurotransmitters.items():
            print(f"  • {nt_name.capitalize():<18} {level:.2f}")
        
        self.sync_history.append({
            'action': 'neurotransmitter_transfer',
            'timestamp': datetime.now()
        })
        
        print("\n✅ Neurotransmitter transfer complete!")
    
    def transfer_neural_network(self):
        """Transfer neural network weights and pathways"""
        print("\n" + "🕸️ " * 40)
        print("TRANSFERRING NEURAL NETWORK")
        print("🕸️ " * 40)
        
        # Transfer synaptic weights
        self.target_brain.neural_network['synaptic_weights'] = np.copy(
            self.source_brain.neural_network['synaptic_weights']
        )
        
        # Transfer neural pathways
        self.target_brain.neural_network['neural_pathways'] = copy.deepcopy(
            self.source_brain.neural_network['neural_pathways']
        )
        
        # Transfer plasticity rate
        self.target_brain.neural_network['plasticity_rate'] = self.source_brain.neural_network['plasticity_rate']
        
        print(f"\n✓ Synaptic weights: {self.target_brain.neural_network['synaptic_weights'].shape}")
        print(f"✓ Neural plasticity: {self.target_brain.neural_network['plasticity_rate']:.4f}")
        
        self.sync_history.append({
            'action': 'neural_network_transfer',
            'timestamp': datetime.now()
        })
        
        print("\n✅ Neural network transfer complete!")
    
    def transfer_metadata(self):
        """Transfer age and experience metadata"""
        print("\n" + "📊" * 40)
        print("TRANSFERRING METADATA")
        print("📊" * 40)
        
        self.target_brain.age_in_cycles = self.source_brain.age_in_cycles
        self.target_brain.total_experiences = self.source_brain.total_experiences
        
        print(f"\n✓ Age in cycles: {self.target_brain.age_in_cycles}")
        print(f"✓ Total experiences: {self.target_brain.total_experiences}")
        
        print("\n✅ Metadata transfer complete!")
    
    def perform_complete_entanglement(self):
        """Perform complete quantum entanglement and transfer all data"""
        print("\n" + "=" * 80)
        print("QUANTUM BRAIN ENTANGLEMENT - COMPLETE SYNCHRONIZATION")
        print("=" * 80)
        
        start_time = datetime.now()
        
        # Establish quantum link
        self.establish_quantum_link()
        
        # Transfer all components
        self.transfer_memories()
        self.transfer_skills()
        self.transfer_emotions()
        self.transfer_habits()
        self.transfer_personality()
        self.transfer_knowledge()
        self.transfer_consciousness()
        self.transfer_neurotransmitters()
        self.transfer_neural_network()
        self.transfer_metadata()
        
        # Save entangled brain
        print("\n" + "💾" * 40)
        print("SAVING ENTANGLED BRAIN")
        print("💾" * 40)
        self.target_brain.save_to_file()
        
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        # Generate entanglement report
        self.generate_entanglement_report(duration)
        
        return True
    
    def generate_entanglement_report(self, duration):
        """Generate detailed entanglement report"""
        print("\n" + "=" * 80)
        print("QUANTUM ENTANGLEMENT REPORT")
        print("=" * 80)
        
        report = {
            'quantum_channel_id': self.quantum_channel_id,
            'source_brain_id': self.source_brain.brain_id,
            'target_brain_id': self.target_brain.brain_id,
            'entanglement_timestamp': datetime.now().isoformat(),
            'entanglement_strength': self.entanglement_strength,
            'duration_seconds': duration,
            'sync_history': self.sync_history,
            'source_state': self.source_brain.get_brain_state(),
            'target_state': self.target_brain.get_brain_state()
        }
        
        # Save report
        report_file = f"entanglement_report_{self.target_brain.brain_id}.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        print(f"\n📊 Entanglement Statistics:")
        print(f"  • Source Brain: {self.source_brain.brain_id}")
        print(f"  • Target Brain: {self.target_brain.brain_id}")
        print(f"  • Entanglement Strength: {self.entanglement_strength * 100:.1f}%")
        print(f"  • Duration: {duration:.2f} seconds")
        print(f"  • Sync Operations: {len(self.sync_history)}")
        
        print(f"\n📊 Verification:")
        print(f"  Source → Target")
        print(f"  Memories: {len(self.source_brain.hippocampus['long_term_memory'])} → {len(self.target_brain.hippocampus['long_term_memory'])}")
        print(f"  Skills: {len(self.source_brain.cerebellum['motor_skills'])} → {len(self.target_brain.cerebellum['motor_skills'])}")
        print(f"  Habits: {len(self.source_brain.basal_ganglia['habits'])} → {len(self.target_brain.basal_ganglia['habits'])}")
        print(f"  Consciousness: {self.source_brain.consciousness['awareness_level']:.2f} → {self.target_brain.consciousness['awareness_level']:.2f}")
        
        print(f"\n✓ Report saved: {report_file}")
        
        print("\n" + "=" * 80)
        print("✅ QUANTUM ENTANGLEMENT SUCCESSFUL")
        print("=" * 80)
        print("\nThe target brain now works EXACTLY like the source brain!")
        print("All knowledge, skills, memories, and behaviors have been transferred.")
        print("\n" + "⚛️ " * 40 + "\n")


# MAIN PROGRAM
if __name__ == "__main__":
    print("\n" + "⚛️ " * 40)
    print("\nQUANTUM BRAIN ENTANGLEMENT SYSTEM")
    print("Transfer complete brain state via quantum entanglement")
    print("\n" + "⚛️ " * 40)
    
    # Get source brain ID
    source_id = input("\nEnter SOURCE Brain ID (the trained brain): ").strip()
    if not source_id:
        print("❌ Source brain ID required!")
        sys.exit(1)
    
    # Get target brain ID
    target_id = input("Enter TARGET Brain ID (the blank brain): ").strip()
    if not target_id:
        print("❌ Target brain ID required!")
        sys.exit(1)
    
    # Load brains
    print(f"\n🔍 Loading brains...")
    try:
        # Try loading as ArtificialBrain first
        try:
            source_brain = ArtificialBrain.load_from_file(source_id)
        except:
            source_brain = BlankArtificialBrain.load_from_file(source_id)
        
        try:
            target_brain = BlankArtificialBrain.load_from_file(target_id)
        except:
            try:
                target_brain = ArtificialBrain.load_from_file(target_id)
            except:
                print(f"❌ Could not load target brain: {target_id}")
                sys.exit(1)
        
        print(f"✓ Source brain loaded: {source_brain.brain_id}")
        print(f"✓ Target brain loaded: {target_brain.brain_id}")
        
    except Exception as e:
        print(f"❌ Error loading brains: {e}")
        sys.exit(1)
    
    # Create entanglement system
    quantum_system = QuantumEntanglement(source_brain, target_brain)
    
    # Perform complete entanglement
    quantum_system.perform_complete_entanglement()
    
    print(f"\n🎉 Success! Brain '{target_id}' now has all the knowledge,")
    print(f"    skills, memories, and behaviors of brain '{source_id}'!")
    print(f"\n📁 Files updated:")
    print(f"  • {target_brain.filepath}")
    print(f"  • {target_brain.brain_id}_summary.json")
    print(f"  • entanglement_report_{target_brain.brain_id}.json")