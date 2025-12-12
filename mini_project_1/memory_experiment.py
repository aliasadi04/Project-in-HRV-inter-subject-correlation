#!/usr/bin/env python3
"""
Memory Experiment System for Human Cognition Course
Implements Free Recall and Serial Recall experiments with various conditions
"""

import csv
import json
import time
import random
import os
from datetime import datetime
from typing import List, Dict, Any, Tuple
import threading
import math

class MemoryExperiment:
    def __init__(self, word_file: str = "three_letter_words.csv"):
        self.word_file = word_file
        self.words = self.load_words()
        self.participant_name = ""
        self.data_file = ""
        self.experiment_data = {}
        self.used_words = set()  # Track used words to avoid immediate repetition
        
        # Experiment configurations
        self.free_recall_experiments = {
            'baseline': {'name': 'Baseline Free Recall', 'condition': 'baseline'},
            'primacy_recency': {'name': 'Primacy/Recency Effect', 'condition': 'baseline'},
            'fast_presentation': {'name': 'Fast Presentation Rate', 'condition': 'fast_rate'},
            'working_memory_task': {'name': 'With Working Memory Task', 'condition': 'working_memory'},
            'with_pause': {'name': 'With Pause Before Recall', 'condition': 'pause'}
        }
        
        self.serial_recall_experiments = {
            'baseline_serial': {'name': 'Baseline Serial Recall', 'condition': 'baseline'},
            'capacity_test': {'name': 'Working Memory Capacity', 'condition': 'capacity'},
            'chunking': {'name': 'Effect of Chunking', 'condition': 'chunking'},
            'articulatory_suppression': {'name': 'Articulatory Suppression', 'condition': 'articulatory'},
            'finger_tapping': {'name': 'Finger Tapping', 'condition': 'finger_tapping'}
        }
        
    def load_words(self) -> List[str]:
        """Load words from CSV file"""
        try:
            with open(self.word_file, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                words = [row[0].strip().lower() for row in reader if row[0].strip()]
                # Remove duplicates while preserving order
                unique_words = []
                seen = set()
                for word in words:
                    if word not in seen:
                        unique_words.append(word)
                        seen.add(word)
                # Shuffle the entire word list for better randomization
                random.shuffle(unique_words)
                print(len(unique_words))
                print(f"Loaded {len(unique_words)} unique words for experiments")
                return unique_words  # Use all unique words
        except FileNotFoundError:
            print(f"Error: Could not find {self.word_file}")
            return []
    
    def setup_participant(self):
        """Setup participant and load/create their data file"""
        print("=== Memory Experiment System ===")
        print("Welcome to the Human Cognition Memory Experiment!")
        print()
        
        self.participant_name = input("Please enter your name: ").strip()
        if not self.participant_name:
            self.participant_name = f"participant_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        self.data_file = f"data_{self.participant_name}_20250923.json"
        
        # Try to load existing data
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.experiment_data = json.load(f)
                print(f"\nFound existing data for {self.participant_name}. Continuing from where you left off...")
            except:
                self.experiment_data = self.init_experiment_data()
        else:
            self.experiment_data = self.init_experiment_data()
            print(f"\nNew participant: {self.participant_name}")
        
        self.save_data()
    
    def init_experiment_data(self) -> Dict:
        """Initialize empty experiment data structure"""
        return {
            'participant_name': self.participant_name,
            'start_date': datetime.now().isoformat(),
            'free_recall': {exp_key: {'completed': False, 'trials': []} 
                           for exp_key in self.free_recall_experiments.keys()},
            'serial_recall': {exp_key: {'completed': False, 'trials': []} 
                             for exp_key in self.serial_recall_experiments.keys()}
        }
    
    def save_data(self):
        """Save experiment data to JSON file"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.experiment_data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def display_word_sequence(self, words: List[str], presentation_rate: float = 1.0):
        """Display words one by one at specified rate"""
        print("\nMemorize the following words:")
        print("=" * 30)
        
        for i, word in enumerate(words):
            # Clear screen with multiple newlines so previous words aren't visible
            print("\n" * 15)
            print(f"{word.upper()}")
            if i < len(words) - 1:  # Don't wait after the last word
                time.sleep(presentation_rate)
        
        # Clear screen after sequence
        time.sleep(1.5)
        print("\n" * 15)
        print("=" * 30)
    
    def working_memory_task(self):
        """Simple arithmetic task for working memory interference"""
        print("\nBefore recalling, please solve these arithmetic problems:")
        problems = [
            (random.randint(10, 99), random.randint(10, 99)),
            (random.randint(10, 99), random.randint(10, 99)),
            (random.randint(10, 99), random.randint(10, 99))
        ]
        
        for a, b in problems:
            while True:
                try:
                    answer = int(input(f"{a} + {b} = "))
                    if answer == a + b:
                        print("Correct!")
                        break
                    else:
                        print("Incorrect, please try again.")
                except ValueError:
                    print("Please enter a number.")
    
    def pause_task(self):
        """Add a pause before recall"""
        print("\nPlease wait for 10 seconds before recalling...")
        for i in range(10, 0, -1):
            print(f"{i}...", end=' ', flush=True)
            time.sleep(1)
        print("\nNow recall the words!")
    
    def articulatory_suppression_task(self):
        """Instruct participant to repeat 'the' during presentation"""
        print("\nDuring word presentation, please continuously say 'the, the, the...' out loud")
        input("Press Enter when ready...")
    
    def finger_tapping_task(self):
        """Instruct participant to tap fingers during presentation"""
        print("\nDuring word presentation, please continuously tap your fingers on the desk")
        input("Press Enter when ready...")
    
    def get_free_recall_response(self) -> List[str]:
        """Get free recall response from participant"""
        print("\nNow, please recall as many words as you can remember.")
        print("Type each word and press Enter. Type 'done' when finished.")
        
        recalled_words = []
        while True:
            word = input("Word: ").strip().lower()
            if word == 'done':
                break
            if word:
                recalled_words.append(word)
        
        return recalled_words
    
    def get_serial_recall_response(self, sequence_length: int) -> List[str]:
        """Get serial recall response from participant"""
        print(f"\nNow, please recall the words IN ORDER.")
        print("Type each word in the position you think it appeared.")
        print("If you don't remember a word, type '?' for that position.")
        
        recalled_words = []
        for i in range(sequence_length):
            word = input(f"Position {i+1}: ").strip().lower()
            recalled_words.append(word if word else '?')
        
        return recalled_words
    
    def analyze_free_recall(self, presented: List[str], recalled: List[str]) -> Dict:
        """Analyze free recall performance"""
        correct_recalls = [word for word in recalled if word in presented]
        
        # Primacy effect (first 3 positions)
        primacy_presented = presented[:3]
        primacy_recalled = [word for word in correct_recalls if word in primacy_presented]
        
        # Recency effect (last 3 positions)
        recency_presented = presented[-3:]
        recency_recalled = [word for word in correct_recalls if word in recency_presented]
        
        return {
            'total_presented': len(presented),
            'total_recalled': len(recalled),
            'correct_recalls': len(correct_recalls),
            'accuracy': len(correct_recalls) / len(presented) if presented else 0,
            'primacy_accuracy': len(primacy_recalled) / len(primacy_presented) if primacy_presented else 0,
            'recency_accuracy': len(recency_recalled) / len(recency_presented) if recency_presented else 0,
            'intrusions': [word for word in recalled if word not in presented],
            'presented_words': presented,
            'recalled_words': recalled,
            'correct_words': correct_recalls
        }
    
    def analyze_serial_recall(self, presented: List[str], recalled: List[str]) -> Dict:
        """Analyze serial recall performance"""
        correct_positions = sum(1 for i, (p, r) in enumerate(zip(presented, recalled)) 
                               if p == r)
        
        # Analyze error types
        order_errors = 0
        item_errors = 0
        
        for i, (presented_word, recalled_word) in enumerate(zip(presented, recalled)):
            if recalled_word != '?' and recalled_word in presented:
                if recalled_word != presented_word:
                    order_errors += 1
            elif recalled_word != '?' and recalled_word not in presented:
                item_errors += 1
        
        return {
            'total_positions': len(presented),
            'correct_positions': correct_positions,
            'position_accuracy': correct_positions / len(presented) if presented else 0,
            'order_errors': order_errors,
            'item_errors': item_errors,
            'omissions': recalled.count('?'),
            'presented_sequence': presented,
            'recalled_sequence': recalled
        }
    
    def run_free_recall_trial(self, condition: str, trial_num: int, total_trials: int) -> Dict:
        """Run a single free recall trial"""
        print(f"\n{'='*60}")
        print(f"Free Recall Trial {trial_num}/{total_trials} - Condition: {condition}")
        print(f"{'='*60}")
        
        # Select random words with better randomization
        if condition == 'chunking':
            # For chunking, select random words and group them
            sequence_length = 12
            available_words = [w for w in self.words if w not in self.used_words]
            if len(available_words) < sequence_length:
                # Reset used words if we run out
                self.used_words.clear()
                available_words = self.words
            selected_words = random.sample(available_words, sequence_length)
        else:
            sequence_length = 15 if condition == 'capacity' else 12
            # Avoid recently used words
            available_words = [w for w in self.words if w not in self.used_words]
            if len(available_words) < sequence_length:
                # Reset used words if we run out
                self.used_words.clear()
                available_words = self.words
            selected_words = random.sample(available_words, sequence_length)
        
        # Track used words
        self.used_words.update(selected_words)
        # Keep only recent words to avoid immediate repetition
        if len(self.used_words) > len(self.words) * 0.3:
            self.used_words.clear()
        
        # Apply condition-specific setup
        if condition == 'articulatory':
            self.articulatory_suppression_task()
        elif condition == 'finger_tapping':
            self.finger_tapping_task()
        
        # Present words
        presentation_rate = 0.5 if condition == 'fast_rate' else 1.0
        
        if condition == 'chunking':
            print("\nWords will be presented in groups. Pay attention to the groupings:")
            for i in range(0, len(selected_words), 3):
                group = selected_words[i:i+3]
                print(f"\nGroup {i//3 + 1}: {' - '.join([word.upper() for word in group])}")
                time.sleep(2)
        else:
            self.display_word_sequence(selected_words, presentation_rate)
        
        # Apply post-presentation conditions
        if condition == 'working_memory':
            self.working_memory_task()
        elif condition == 'pause':
            self.pause_task()
        else:
            print("\nPresentation complete.")
        
        # Get recall
        recalled_words = self.get_free_recall_response()
        
        # Analyze results
        analysis = self.analyze_free_recall(selected_words, recalled_words)
        
        # Store trial data
        trial_data = {
            'trial_number': trial_num,
            'condition': condition,
            'timestamp': datetime.now().isoformat(),
            'analysis': analysis
        }
        
        # Show immediate feedback
        print(f"\nTrial {trial_num} Results:")
        print(f"Accuracy: {analysis['accuracy']:.2%}")
        print(f"Words recalled: {analysis['correct_recalls']}/{analysis['total_presented']}")
        
        return trial_data
    
    def run_serial_recall_trial(self, condition: str, trial_num: int, total_trials: int) -> Dict:
        """Run a single serial recall trial"""
        print(f"\n{'='*60}")
        print(f"Serial Recall Trial {trial_num}/{total_trials} - Condition: {condition}")
        print(f"{'='*60}")
        
        # Determine sequence length based on condition
        if condition == 'capacity':
            # Start with length 4 and increase
            base_length = 4 + (trial_num - 1) // 4  # Increase every 4 trials
            sequence_length = min(base_length, 9)
        else:
            sequence_length = 7
        
        # Select random words with better randomization
        available_words = [w for w in self.words if w not in self.used_words]
        if len(available_words) < sequence_length:
            # Reset used words if we run out
            self.used_words.clear()
            available_words = self.words
        selected_words = random.sample(available_words, sequence_length)
        
        # Track used words
        self.used_words.update(selected_words)
        # Keep only recent words to avoid immediate repetition
        if len(self.used_words) > len(self.words) * 0.3:
            self.used_words.clear()
        
        # Apply condition-specific setup
        if condition == 'articulatory':
            self.articulatory_suppression_task()
        elif condition == 'finger_tapping':
            self.finger_tapping_task()
        
        # Present words
        if condition == 'chunking':
            print("\nWords will be presented with natural pauses for chunking:")
            for i, word in enumerate(selected_words):
                print(f"\n{word.upper()}")
                if (i + 1) % 3 == 0 and i < len(selected_words) - 1:
                    time.sleep(1.5)  # Longer pause every 3 words
                else:
                    time.sleep(0.8)
        else:
            self.display_word_sequence(selected_words, 1.0)
        
        print("\nPresentation complete.")
        
        # Get recall
        recalled_sequence = self.get_serial_recall_response(sequence_length)
        
        # Analyze results
        analysis = self.analyze_serial_recall(selected_words, recalled_sequence)
        
        # Store trial data
        trial_data = {
            'trial_number': trial_num,
            'condition': condition,
            'sequence_length': sequence_length,
            'timestamp': datetime.now().isoformat(),
            'analysis': analysis
        }
        
        # Show immediate feedback
        print(f"\nTrial {trial_num} Results:")
        print(f"Position Accuracy: {analysis['position_accuracy']:.2%}")
        print(f"Correct positions: {analysis['correct_positions']}/{analysis['total_positions']}")
        
        return trial_data
    
    def run_experiment_set(self, experiment_type: str, experiments_dict: Dict):
        """Run a set of experiments (either free recall or serial recall)"""
        print(f"\n{'='*80}")
        print(f"Starting {experiment_type.upper()} Experiments")
        print(f"{'='*80}")
        
        for exp_key, exp_info in experiments_dict.items():
            if self.experiment_data[experiment_type][exp_key]['completed']:
                print(f"\n{exp_info['name']} already completed. Skipping...")
                continue
            
            print(f"\n{'='*60}")
            print(f"Experiment: {exp_info['name']}")
            print(f"{'='*60}")
            
            # Get number of completed trials
            completed_trials = len(self.experiment_data[experiment_type][exp_key]['trials'])
            total_trials = 20
            
            print(f"Progress: {completed_trials}/{total_trials} trials completed")
            
            if completed_trials >= total_trials:
                self.experiment_data[experiment_type][exp_key]['completed'] = True
                self.save_data()
                continue
            
            input(f"\nPress Enter to start {exp_info['name']}...")
            
            # Run remaining trials
            for trial_num in range(completed_trials + 1, total_trials + 1):
                if experiment_type == 'free_recall':
                    trial_data = self.run_free_recall_trial(exp_info['condition'], trial_num, total_trials)
                else:  # serial_recall
                    trial_data = self.run_serial_recall_trial(exp_info['condition'], trial_num, total_trials)
                
                # Save trial data
                self.experiment_data[experiment_type][exp_key]['trials'].append(trial_data)
                self.save_data()
                
                # Ask if they want to continue
                if trial_num < total_trials:
                    while True:
                        continue_choice = input("\nContinue with next trial? (y/n/quit): ").lower().strip()
                        if continue_choice in ['y', 'yes']:
                            break
                        elif continue_choice in ['n', 'no']:
                            print("Progress saved. You can continue later.")
                            return
                        elif continue_choice in ['quit', 'q']:
                            print("Exiting experiment. Progress saved.")
                            return
                        else:
                            print("Please enter 'y', 'n', or 'quit'")
            
            # Mark experiment as completed
            self.experiment_data[experiment_type][exp_key]['completed'] = True
            self.save_data()
            print(f"\n{exp_info['name']} completed!")
    
    def show_progress(self):
        """Show current experiment progress"""
        print(f"\n{'='*60}")
        print(f"Progress for {self.participant_name}")
        print(f"{'='*60}")
        
        print("\nFree Recall Experiments:")
        for exp_key, exp_info in self.free_recall_experiments.items():
            completed = self.experiment_data['free_recall'][exp_key]['completed']
            trial_count = len(self.experiment_data['free_recall'][exp_key]['trials'])
            status = "✓ Completed" if completed else f"In Progress ({trial_count}/20)"
            print(f"  {exp_info['name']}: {status}")
        
        print("\nSerial Recall Experiments:")
        for exp_key, exp_info in self.serial_recall_experiments.items():
            completed = self.experiment_data['serial_recall'][exp_key]['completed']
            trial_count = len(self.experiment_data['serial_recall'][exp_key]['trials'])
            status = "✓ Completed" if completed else f"In Progress ({trial_count}/20)"
            print(f"  {exp_info['name']}: {status}")
    
    def main_menu(self):
        """Main experiment menu"""
        while True:
            print(f"\n{'='*80}")
            print("MEMORY EXPERIMENT SYSTEM - MAIN MENU")
            print(f"{'='*80}")
            print("1. Run Free Recall Experiments")
            print("2. Run Serial Recall Experiments") 
            print("3. Show Progress")
            print("4. Exit")
            
            choice = input("\nSelect option (1-4): ").strip()
            
            if choice == '1':
                self.run_experiment_set('free_recall', self.free_recall_experiments)
            elif choice == '2':
                self.run_experiment_set('serial_recall', self.serial_recall_experiments)
            elif choice == '3':
                self.show_progress()
            elif choice == '4':
                print(f"\nExperiment session ended. Data saved to: {self.data_file}")
                break
            else:
                print("Invalid choice. Please select 1-4.")
    
    def run(self):
        """Main entry point"""
        if not self.words:
            print("Error: No words loaded. Please check your word file.")
            return
        
        self.setup_participant()
        self.main_menu()

if __name__ == "__main__":
    experiment = MemoryExperiment()
    experiment.run()
