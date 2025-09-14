from my_blockchain import Blockchain, Block
import time


def main():
    my_chain = Blockchain()

    print("Mining block 1...")
    my_chain.add_block(Block(1, "", time.time(), {"amount": 10}))

    print("Mining block 2...")
    my_chain.add_block(Block(2, "", time.time(), {"amount": 25}))

    print("\nBlockchain valid?", my_chain.is_chain_valid())

    print("\n--- Blockchain Data ---")
    for block in my_chain.chain:
        print(vars(block))  # print block details as dictionary


if __name__ == "__main__":
    main()
