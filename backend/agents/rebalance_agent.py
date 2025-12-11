from typing import List, Dict, Any, Tuple
import random

class Rebalancer:
    @staticmethod
    def calculate_current_allocation(portfolio: List[Dict[str, Any]]) -> Dict[str, float]:
        """Calculate current allocation percentages for each asset."""
        total_value = sum(asset.get('value', 0) for asset in portfolio)
        if total_value == 0:
            return {}
            
        allocations = {}
        for asset in portfolio:
            asset_name = asset.get('asset', 'Unknown')
            allocations[asset_name] = (asset.get('value', 0) / total_value) * 100
            
        return allocations

    @staticmethod
    def get_target_allocation(risk_profile: str) -> Dict[str, float]:
        """Get target allocation based on risk profile."""
        # Simplified target allocations
        allocations = {
            'Conservative': {
                'Stocks': 40,
                'Bonds': 50,
                'Cash': 10
            },
            'Moderate': {
                'Stocks': 60,
                'Bonds': 30,
                'Cash': 10
            },
            'Aggressive': {
                'Stocks': 80,
                'Bonds': 15,
                'Cash': 5
            }
        }
        
        # Default to moderate if risk profile not found
        return allocations.get(risk_profile, allocations['Moderate'])

    @staticmethod
    def map_asset_to_category(asset_name: str) -> str:
        """Map specific assets to broader categories."""
        asset_name = asset_name.lower()
        if 'cash' in asset_name:
            return 'Cash'
        elif any(bond in asset_name for bond in ['bond', 'treasury', 'fixed']):
            return 'Bonds'
        else:
            return 'Stocks'

    @staticmethod
    def rebalance(portfolio: List[Dict[str, Any]], risk_profile: str = 'Moderate') -> Dict[str, Any]:
        """
        Generate rebalancing recommendations.
        
        Args:
            portfolio: Current portfolio with asset details
            risk_profile: User's risk tolerance (Conservative, Moderate, Aggressive)
            
        Returns:
            Dict containing rebalancing actions and new allocation
        """
        # Calculate current allocation
        current_alloc = Rebalancer.calculate_current_allocation(portfolio)
        
        # Get target allocation based on risk profile
        target_alloc = Rebalancer.get_target_allocation(risk_profile)
        
        # Categorize assets
        asset_categories = {}
        for asset in portfolio:
            asset_name = asset.get('asset', 'Unknown')
            category = Rebalancer.map_asset_to_category(asset_name)
            asset_categories[asset_name] = category
        
        # Calculate current allocation by category
        current_category_alloc = {}
        for asset, alloc in current_alloc.items():
            category = asset_categories.get(asset, 'Other')
            current_category_alloc[category] = current_category_alloc.get(category, 0) + alloc
        
        # Generate rebalancing actions
        actions = []
        for category, target_pct in target_alloc.items():
            current_pct = current_category_alloc.get(category, 0)
            diff = target_pct - current_pct
            
            if abs(diff) < 5:  # Within 5% threshold
                continue
                
            if diff > 0:
                # Need to buy more of this category
                actions.append({
                    'action': 'BUY',
                    'category': category,
                    'amount_percent': round(diff, 2),
                    'reason': f'Increase allocation to {category} from {current_pct:.1f}% to {target_pct}%'
                })
            else:
                # Need to sell some of this category
                actions.append({
                    'action': 'SELL',
                    'category': category,
                    'amount_percent': round(-diff, 2),
                    'reason': f'Reduce allocation to {category} from {current_pct:.1f}% to {target_pct}%'
                })
        
        # If no actions needed but portfolio not empty, suggest tax-loss harvesting
        if not actions and portfolio:
            actions.append({
                'action': 'HOLD',
                'details': 'Portfolio is well-balanced. Consider tax-loss harvesting opportunities.'
            })
        
        return {
            'current_allocation': current_alloc,
            'target_allocation': target_alloc,
            'risk_profile': risk_profile,
            'actions': actions,
            'summary': f'Recommended rebalancing for {risk_profile} risk profile'
        }
