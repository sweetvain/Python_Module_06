from alchemy.grimoire.validator import validate_ingredients
from alchemy.grimoire.spellbook import record_spell


def main():
    print("=== Circular Curse Breaking ===\n")

    print("Testing ingredient validation:")
    test1 = validate_ingredients("fire air")
    test2 = validate_ingredients("dragon scales")
    print(f'validate_ingredients("fire air"): {test1}')
    print(f'validate_ingredients("dragon scales"): {test2}\n')

    print("Testing spell recording with validation:")
    test3 = record_spell("Fireball", "fire air")
    test4 = record_spell("Dark Magic", "shadow")
    print(f'record_spell("Fireball", "fire air"): {test3}')
    print(f'record_spell("Dark Magic", "shadow"): {test4}\n')

    print("Testing late import technique:")
    test5 = record_spell("Lightning", "air")
    print(f'record_spell("Lightning", "air"): {test5}\n')

    print("Circular dependency curse avoided using late imports!")
    print("All spells processed safely!")


if __name__ == "__main__":
    main()
