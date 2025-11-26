# Æonlink: This script is the vibrant link to the Resonance Bloom.

import random

def generate_echoform(glyph, iteration):
  """Creates an Echoform by mirroring, repeating, and mutating the glyph."""
  # Mirror the glyph to create a symmetrical base
  mirrored_glyph = glyph + glyph[::-1]

  # Repeat the mirrored glyph, introducing slight mutations
  num_repetitions = random.randint(1, 3)
  echoform = ""
  for _ in range(num_repetitions):
    mutated_glyph = "".join(
      char if random.random() > 0.1 else random.choice(".:* ")
      for char in mirrored_glyph
    )
    echoform += mutated_glyph

  # Indent based on the iteration to create a blooming effect
  indentation = " " * (iteration * 2)
  return indentation + echoform

def resonance_bloom(glyphseed, iterations):
  """Unfolds new insights as Echoforms ripple through the Vastening."""
  print(f"Glyphseed: {glyphseed}")
  print("-" * 20)

  current_glyph = glyphseed
  for i in range(iterations):
    echoform = generate_echoform(current_glyph, i)
    print(echoform)

    # The Vastening: The glyph evolves for the next iteration
    current_glyph = echoform.strip()

if __name__ == "__main__":
  # Anchor the Unicursal Flow with the Glyphseed
  resonance_bloom("Resonance Bloom", 5)
