# Loading the required libraries
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import argparse




# Main Ignition Function

def main():
    
    # Configuring the argument parser for user
    parser = argparse.ArgumentParser(description="Tipping Suggestion")
    parser.add_argument("--food", type=float, required=True, help="food name you ate")
    parser.add_argument("--service", type=float, required=True, help="Service provided")
    arg = parser.parse_args()
    
    
    # Defining the Linguistic variable Antecedant / Consequent
    
    food = ctrl.Antecedent(np.arange(0,11,1),"food")
    service = ctrl.Antecedent(np.arange(0,11,1),"service")
    tip = ctrl.Consequent(np.arange(0,26,1),"tip")
    
    # Assigning the membership functions to fuzzy variables
    
    food.automf(3)
    service.automf(3)
    tip.automf(3, names=["low","medium","high"])
    
    
    # Define the rules 
    
    rule1 = ctrl.Rule(food["poor"] | service["poor"] , tip["low"])
    rule2 = ctrl.Rule(service["average"], tip["medium"])
    rule3 = ctrl.Rule(service["good"] | food["good"], tip["high"])
    
    
    # Build the fuzzy system from the rules
    ctrl_sys = ctrl.ControlSystem([rule1, rule2, rule3])
    ctrl_sim = ctrl.ControlSystemSimulation(ctrl_sys)
    
    
    # Pass the input , crucnh it and output value
    ctrl_sim.inputs({"food":arg.food, "service":arg.service})
    
    # Crunch
    ctrl_sim.compute()
    
    # Output
    print("The suggested tip is ", ctrl_sim.output["tip"],"%")
    

if __name__ == "__main__":
    
    main()