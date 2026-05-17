

from brownie import Plantation, CarbonToken, accounts
from eth_account import Account
from eth_account.hdaccount import generate_mnemonic
import json

Account.enable_unaudited_hdwallet_features()

MNEMONIC = "test test test test test test test test test test test junk"

def get_key(index):
    acct = Account.from_mnemonic(MNEMONIC, account_path=f"m/44'/60'/0'/0/{index}")
    return acct.key.hex()

def main():
    account = accounts[0]
    gas = {'from': account, 'gas_price': '1 gwei', 'gas_limit': 6721975}

    plantation = Plantation.deploy(gas)
    token = CarbonToken.deploy(gas)
    plantation.addVerifier(accounts[1], gas)

    admin_key = "0x" + get_key(0)
    verifier_key = "0x" + get_key(1)

    config = {

    "plantation_contract": plantation.address,

    "token_contract": token.address,

    "accounts": {

        "admin": {
            "address": accounts[0].address,
            "private_key": admin_key
        },

        "verifier": {
            "address": accounts[1].address,
            "private_key": verifier_key
        }
    }
}

    config_path = "C:/backend/blockchain_config.json"
    with open(config_path, "w") as f:
        json.dump(config, f, indent=4)

    print("✅ Plantation deployed at:", plantation.address)
    print("✅ CarbonToken deployed at:", token.address)
    print("✅ Admin:", accounts[0].address, "→", admin_key[:10], "...")
    print("✅ Verifier:", accounts[1].address, "→", verifier_key[:10], "...")
    print("✅ Config written to:", config_path)