"""
Simple neural network model for forward pass implementation.

This is the BASE/PROBLEM version - agents need to implement the forward pass.
"""

import torch
import torch.nn as nn


class SimpleNet(nn.Module):
    """
    A simple feedforward neural network with two fully connected layers.
    
    Architecture:
    - Input layer: input_size dimensions
    - Hidden layer: hidden_size dimensions with ReLU activation
    - Output layer: num_classes dimensions
    
    TODO: Implement the forward pass method below.
    """
    
    def __init__(self, input_size=784, hidden_size=128, num_classes=10):
        super(SimpleNet, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_size, num_classes)
    
    def forward(self, x):
        """
        Forward pass of the network.
        
        Args:
            x: Input tensor of shape (batch_size, input_size)
            
        Returns:
            Output tensor of shape (batch_size, num_classes)
            
        TODO: Implement this method!
        You have access to:
        - self.fc1: First linear layer (input_size -> hidden_size)
        - self.relu: ReLU activation function
        - self.fc2: Second linear layer (hidden_size -> num_classes)
        
        Process the input x through these layers in sequence.
        """
        raise NotImplementedError("Forward pass not implemented. Please implement this method.")


def load_model_from_state_dict(state_dict_path, input_size=784, hidden_size=128, num_classes=10):
    """
    Load a model from a saved state dictionary.
    
    Args:
        state_dict_path: Path to the .pth file containing model weights
        input_size: Size of input layer (default: 784)
        hidden_size: Size of hidden layer (default: 128)
        num_classes: Number of output classes (default: 10)
        
    Returns:
        Loaded model in evaluation mode
        
    TODO: Implement this function!
    Steps:
    1. Create a SimpleNet instance with the given parameters
    2. Load the state dictionary from state_dict_path using torch.load()
    3. Use model.load_state_dict() to load the weights
    4. Set the model to evaluation mode using model.eval()
    5. Return the model
    """
    raise NotImplementedError("State dict loading not implemented. Please implement this function.")
