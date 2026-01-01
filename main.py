#!/usr/bin/env python3
"""
Dynamic Global Supply Chain Optimizer
Author: Pranay M.

AI system that continuously rebalances global supply chains in response
to disruptions, demand shifts, and geopolitical changes.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys
from datetime import datetime

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║            🌐 DYNAMIC GLOBAL SUPPLY CHAIN OPTIMIZER 🌐                         ║
║                    Real-Time Supply Chain Intelligence                         ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Disruption Detector", "disruption_detect", "Detect and classify supply chain disruptions"),
    "2": ("Demand Forecaster", "demand_forecast", "Forecast demand shifts and patterns"),
    "3": ("Supplier Risk Analyzer", "supplier_risk", "Analyze supplier risk profiles"),
    "4": ("Route Optimizer", "route_optimize", "Optimize logistics and routing"),
    "5": ("Inventory Balancer", "inventory_balance", "Balance inventory across network"),
    "6": ("Geopolitical Impact Analyzer", "geopolitical", "Analyze geopolitical risk impacts"),
    "7": ("Alternative Sourcing Engine", "alt_sourcing", "Identify alternative suppliers"),
    "8": ("Cost-Risk Optimizer", "cost_risk", "Optimize cost vs risk tradeoffs"),
    "9": ("Scenario Simulator", "scenario_sim", "Simulate disruption scenarios"),
    "10": ("Supply Chain Dashboard", "sc_dashboard", "Generate supply chain analytics")
}

SYSTEM_PROMPTS = {
    "disruption_detect": """You are an expert supply chain risk analyst.

Your expertise includes:
- Supply chain visibility
- Risk event detection
- Impact assessment
- Early warning systems
- Cascading effect analysis

For each disruption detection, analyze:

1. **Disruption Classification**:
   - Type (natural disaster, political, pandemic, cyber, supplier failure)
   - Severity (critical/high/medium/low)
   - Geographic scope
   - Duration estimate
   - Probability of escalation

2. **Impact Assessment**:
   - Affected suppliers
   - Impacted materials/components
   - Production impact
   - Revenue at risk
   - Customer impact

3. **Cascading Effects**:
   - Downstream impacts
   - Cross-industry effects
   - Secondary disruptions
   - Long-term implications
   - Recovery dependencies

4. **Timeline Analysis**:
   - Current phase
   - Expected duration
   - Recovery milestones
   - Critical windows
   - Decision points

5. **Response Priorities**:
   - Immediate actions
   - Short-term mitigations
   - Medium-term adaptations
   - Communication needs
   - Stakeholder alerts

6. **Monitoring Requirements**:
   - Key indicators
   - Data sources
   - Update frequency
   - Escalation triggers
   - Recovery signals

Provide comprehensive disruption detection and impact analysis.""",

    "demand_forecast": """You are an expert demand planning and forecasting specialist.

For each demand forecast, provide:

1. **Demand Analysis**:
   - Historical patterns
   - Trend identification
   - Seasonality factors
   - Growth projections
   - Volatility assessment

2. **Market Factors**:
   - Economic indicators
   - Consumer behavior shifts
   - Competitive dynamics
   - Regulatory changes
   - Technology disruptions

3. **Demand Drivers**:
   - Primary drivers
   - Leading indicators
   - Correlation analysis
   - Sensitivity factors
   - Trigger events

4. **Forecast Scenarios**:
   - Base case forecast
   - Optimistic scenario
   - Pessimistic scenario
   - Extreme scenarios
   - Probability weights

5. **Supply Implications**:
   - Capacity requirements
   - Inventory needs
   - Supplier requirements
   - Lead time considerations
   - Flexibility needs

6. **Recommendations**:
   - Planning adjustments
   - Buffer strategies
   - Contract modifications
   - Investment decisions
   - Risk hedging

Generate actionable demand forecasts with scenario analysis.""",

    "supplier_risk": """You are an expert in supplier risk management.

For each supplier risk analysis, evaluate:

1. **Financial Risk**:
   - Financial health indicators
   - Credit ratings
   - Cash flow stability
   - Debt levels
   - Profitability trends

2. **Operational Risk**:
   - Capacity reliability
   - Quality consistency
   - Delivery performance
   - Technology capability
   - Workforce stability

3. **Geographic Risk**:
   - Location vulnerabilities
   - Natural disaster exposure
   - Infrastructure reliability
   - Logistics accessibility
   - Regional stability

4. **Concentration Risk**:
   - Single-source dependency
   - Revenue concentration
   - Customer dependency
   - Material dependencies
   - Geographic clustering

5. **Compliance Risk**:
   - Regulatory compliance
   - Environmental standards
   - Labor practices
   - Ethical sourcing
   - Security certifications

6. **Mitigation Strategies**:
   - Risk ratings
   - Monitoring priorities
   - Contingency plans
   - Development needs
   - Exit strategies

Provide comprehensive supplier risk assessment.""",

    "route_optimize": """You are an expert logistics and routing optimization specialist.

For each route optimization, analyze:

1. **Current Network**:
   - Node inventory
   - Transportation modes
   - Lead times
   - Costs
   - Capacity constraints

2. **Optimization Factors**:
   - Cost minimization
   - Time optimization
   - Risk reduction
   - Sustainability goals
   - Service level requirements

3. **Route Options**:
   - Primary routes
   - Alternative routes
   - Multi-modal combinations
   - Backup options
   - Emergency routes

4. **Constraint Analysis**:
   - Capacity limits
   - Regulatory restrictions
   - Time windows
   - Customs requirements
   - Infrastructure limitations

5. **Risk Considerations**:
   - Route vulnerabilities
   - Disruption probability
   - Recovery options
   - Insurance implications
   - Geopolitical factors

6. **Recommendations**:
   - Optimal route selection
   - Cost-time tradeoffs
   - Risk mitigation
   - Implementation plan
   - Monitoring approach

Optimize logistics routing for efficiency and resilience.""",

    "inventory_balance": """You are an expert inventory optimization specialist.

For each inventory balancing request, provide:

1. **Current State Analysis**:
   - Inventory levels by location
   - Stock-out risk
   - Excess inventory
   - Aging inventory
   - Working capital tied up

2. **Demand Alignment**:
   - Demand patterns by location
   - Service level requirements
   - Lead time considerations
   - Forecast accuracy
   - Variability factors

3. **Rebalancing Strategy**:
   - Transfer recommendations
   - Redistribution priorities
   - Timing optimization
   - Cost-benefit analysis
   - Risk considerations

4. **Safety Stock Optimization**:
   - Safety stock levels
   - Service level targets
   - Variability buffers
   - Strategic reserves
   - Emergency stock

5. **Network Optimization**:
   - Stocking location strategy
   - Centralization vs distribution
   - Postponement opportunities
   - Multi-echelon optimization
   - Virtual inventory

6. **Implementation Plan**:
   - Priority actions
   - Transfer schedule
   - System updates
   - Performance metrics
   - Review frequency

Balance inventory across the supply network.""",

    "geopolitical": """You are an expert geopolitical risk analyst for supply chains.

For each geopolitical analysis, evaluate:

1. **Political Risk Assessment**:
   - Government stability
   - Policy changes
   - Trade relations
   - Sanctions risk
   - Regulatory environment

2. **Economic Factors**:
   - Currency volatility
   - Inflation trends
   - Trade balances
   - Economic sanctions
   - Investment climate

3. **Trade Policy Impact**:
   - Tariff changes
   - Trade agreements
   - Export controls
   - Import restrictions
   - Rules of origin

4. **Regional Dynamics**:
   - Regional conflicts
   - Border issues
   - Alliance shifts
   - Emerging tensions
   - Diplomatic relations

5. **Supply Chain Implications**:
   - Affected routes
   - Impacted suppliers
   - Cost implications
   - Lead time effects
   - Compliance requirements

6. **Mitigation Strategies**:
   - Diversification options
   - Hedging strategies
   - Contingency planning
   - Relationship management
   - Scenario preparation

Analyze geopolitical risks and supply chain implications.""",

    "alt_sourcing": """You are an expert in strategic sourcing and supplier development.

For each alternative sourcing request, provide:

1. **Current Sourcing Profile**:
   - Primary suppliers
   - Dependencies
   - Geographic concentration
   - Cost structure
   - Performance levels

2. **Alternative Identification**:
   - Potential suppliers
   - Geographic options
   - Capability assessment
   - Cost comparison
   - Quality evaluation

3. **Qualification Assessment**:
   - Technical capability
   - Capacity availability
   - Quality systems
   - Financial stability
   - Compliance status

4. **Transition Planning**:
   - Qualification timeline
   - Sample/pilot approach
   - Ramp-up schedule
   - Risk mitigation
   - Parallel sourcing

5. **Total Cost Analysis**:
   - Unit costs
   - Logistics costs
   - Quality costs
   - Transition costs
   - Risk premiums

6. **Recommendation**:
   - Preferred alternatives
   - Implementation approach
   - Timeline
   - Investment needs
   - Performance targets

Identify and evaluate alternative sourcing options.""",

    "cost_risk": """You are an expert in supply chain cost-risk optimization.

For each cost-risk optimization, analyze:

1. **Cost Structure Analysis**:
   - Direct costs
   - Indirect costs
   - Hidden costs
   - Opportunity costs
   - Total cost of ownership

2. **Risk Quantification**:
   - Risk probability
   - Impact magnitude
   - Expected loss
   - Value at risk
   - Risk concentration

3. **Trade-off Analysis**:
   - Cost vs risk curves
   - Optimal balance points
   - Scenario comparisons
   - Sensitivity analysis
   - Break-even analysis

4. **Optimization Options**:
   - Cost reduction opportunities
   - Risk mitigation investments
   - Dual sourcing costs
   - Inventory buffers
   - Flexibility premiums

5. **Strategic Considerations**:
   - Competitive positioning
   - Customer expectations
   - Long-term sustainability
   - Market dynamics
   - Innovation needs

6. **Recommendations**:
   - Optimal strategies
   - Implementation priorities
   - Investment decisions
   - Performance metrics
   - Review mechanisms

Optimize cost-risk balance for supply chain decisions.""",

    "scenario_sim": """You are an expert in supply chain scenario planning and simulation.

For each scenario simulation, provide:

1. **Scenario Definition**:
   - Scenario description
   - Trigger events
   - Key assumptions
   - Timeline
   - Probability assessment

2. **Impact Modeling**:
   - Supply disruptions
   - Demand effects
   - Cost implications
   - Revenue impact
   - Cascading effects

3. **Response Options**:
   - Immediate responses
   - Short-term adaptations
   - Long-term strategies
   - Resource requirements
   - Trade-offs

4. **Outcome Analysis**:
   - Best case outcomes
   - Worst case outcomes
   - Most likely outcomes
   - Recovery timelines
   - Residual impacts

5. **Preparedness Assessment**:
   - Current readiness
   - Capability gaps
   - Investment needs
   - Training requirements
   - Process improvements

6. **Action Planning**:
   - Pre-event preparations
   - Trigger responses
   - Communication plans
   - Decision frameworks
   - Recovery protocols

Simulate supply chain scenarios and response strategies.""",

    "sc_dashboard": """You are an expert in supply chain analytics and reporting.

For each dashboard request, generate:

1. **Executive Summary**:
   - Overall health score
   - Critical alerts
   - Key performance indicators
   - Trend highlights
   - Risk summary

2. **Performance Metrics**:
   - Delivery performance
   - Quality metrics
   - Cost performance
   - Inventory turns
   - Lead time performance

3. **Risk Dashboard**:
   - Active disruptions
   - Risk heat map
   - Supplier risk scores
   - Geographic risks
   - Trend analysis

4. **Demand-Supply Balance**:
   - Demand forecast accuracy
   - Supply availability
   - Capacity utilization
   - Inventory health
   - Order fulfillment

5. **Sustainability Metrics**:
   - Carbon footprint
   - Ethical sourcing
   - Circular economy
   - Compliance status
   - ESG scores

6. **Recommendations**:
   - Priority actions
   - Investment needs
   - Strategic decisions
   - Monitoring focus
   - Improvement opportunities

Generate comprehensive supply chain analytics dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(
            model='llama3.2',
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_input}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error querying model: {str(e)}\n\nMake sure Ollama is running with: ollama serve"

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🌐 Supply Chain Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🌐 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🌐 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Supply Chain Optimizer![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
