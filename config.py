"""
Configuration and environment management for NFT-T minting service.
All secrets loaded from environment variables with fallback defaults.
"""
import os
from typing import Dict, Any
from dataclasses import dataclass
from pathlib import Path
import logging

@dataclass
class FirebaseConfig:
    """Firebase configuration with validation"""
    project_id: str
    private_key_id: str
    private_key: str
    client_email: str
    client_id: str
    database_url: str
    
    @classmethod
    def from_env(cls) -> 'FirebaseConfig':
        """Load Firebase config from environment with validation"""
        private_key = os.getenv('FIREBASE_PRIVATE_KEY', '').replace('\\n', '\n')
        
        config = cls(
            project_id=os.getenv('FIREBASE_PROJECT_ID', 'nft-telemetry-dev'),
            private_key_id=os.getenv('FIREBASE_PRIVATE_KEY_ID', ''),
            private_key=private_key,
            client_email=os.getenv('FIREBASE_CLIENT_EMAIL', ''),
            client_id=os.getenv('FIREBASE_CLIENT_ID', ''),
            database_url=os.getenv('FIREBASE_DATABASE_URL', '')
        )
        
        # Validate critical config
        if not config.private_key or not config.client_email:
            raise ValueError("Firebase credentials incomplete. Check FIREBASE_PRIVATE_KEY and FIREBASE_CLIENT_EMAIL")
        
        return config

@dataclass
class ExchangeConfig:
    """Cryptocurrency exchange configuration"""
    exchange_id: str = 'binance'
    api_key: str = ''
    api_secret: str = ''
    stablecoin: str = 'USDT'
    
    @classmethod
    def