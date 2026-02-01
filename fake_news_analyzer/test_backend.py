from model import FakeNewsModel
import os

print("--- Testing FakeNewsModel ---")
try:
    # 1. Initialize and Train
    print("Initializing model (training)...")
    model = FakeNewsModel()
    print("Model initialized successfully.")

    # 2. Test Real News
    real_text = "The city council approved the new budget for public parks improvement."
    print(f"\nTesting Real Text: '{real_text}'")
    res_real = model.analyze_text(real_text)
    print(f"Result: {res_real}")

    # 3. Test Fake News
    fake_text = "Aliens have landed and are demanding free chocolate from the president!"
    print(f"\nTesting Fake Text: '{fake_text}'")
    res_fake = model.analyze_text(fake_text)
    print(f"Result: {res_fake}")

    # 4. Test Image Mock
    print("\nTesting Image Analysis (Mock)...")
    img_score = model.analyze_image("dummy.jpg")
    print(f"Image Score Shift: {img_score}")

    print("\n--- Model Test Passed ---")
except Exception as e:
    print(f"\n!!! Model Test Failed: {e}")
    raise e
