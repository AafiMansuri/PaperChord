import os
import json
import torch
from datasets import load_dataset
from transformers import (
    T5Tokenizer,
    T5ForConditionalGeneration,
    TrainingArguments,
    Trainer
)

MODEL_NAME = "t5-small"
TRAIN_FILE = "training\\data_generation\\datasets\\v3.1\\train_data.json"
VAL_FILE = "training\\data_generation\\datasets\\v3.1\\val_data.json"
OUTPUT_DIR = "t5-chord-generator-v3.1"
LOGGING_DIR = "logs"

LEARNING_RATE = 5e-5
NUM_EPOCHS = 6
PER_DEVICE_BATCH_SIZE = 16
MAX_INPUT_LENGTH = 64
MAX_TARGET_LENGTH = 16

def preprocess_data(examples, tokenizer):
    """Tokenize the input and output texts."""
    prefix = "generate chord progression: "
    inputs = [prefix + doc for doc in examples["input"]]

    model_inputs = tokenizer(
        inputs,
        max_length=MAX_INPUT_LENGTH,
        truncation=True,
        padding="max_length"
    )

    with tokenizer.as_target_tokenizer():
        labels = tokenizer(
            examples["output"],
            max_length=MAX_TARGET_LENGTH,
            truncation=True,
            padding="max_length"
        )

    model_inputs["labels"] = labels["input_ids"]
    return model_inputs

def main():
    """Main function to load data, initialize, and train the model."""
    print(f"Using {TRAIN_FILE} and {VAL_FILE}")

    print(f"Loading tokenizer and model for '{MODEL_NAME}'...")
    tokenizer = T5Tokenizer.from_pretrained(MODEL_NAME)
    model = T5ForConditionalGeneration.from_pretrained(MODEL_NAME)

    print("Loading datasets...")
    data_files = {"train": TRAIN_FILE, "validation": VAL_FILE}
    raw_datasets = load_dataset("json", data_files=data_files)

    print("Tokenizing and preprocessing datasets...")
    tokenized_datasets = raw_datasets.map(
        lambda examples: preprocess_data(examples, tokenizer),
        batched=True,
        remove_columns=raw_datasets["train"].column_names
    )

    print(f"\nTraining set size: {len(tokenized_datasets['train'])}")
    print(f"Validation set size: {len(tokenized_datasets['validation'])}")

    print("Setting up training arguments...")
    use_fp16 = torch.cuda.is_available()

    training_args = TrainingArguments(
        output_dir=OUTPUT_DIR,
        num_train_epochs=NUM_EPOCHS,
        per_device_train_batch_size=PER_DEVICE_BATCH_SIZE,
        per_device_eval_batch_size=PER_DEVICE_BATCH_SIZE,
        learning_rate=LEARNING_RATE,
        weight_decay=0.01,
        fp16=use_fp16,
        eval_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
        metric_for_best_model="eval_loss",
        greater_is_better=False,
        logging_dir=LOGGING_DIR,
        logging_strategy="steps",
        logging_steps=100,
        report_to="none",
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized_datasets["train"],
        eval_dataset=tokenized_datasets["validation"],
        tokenizer=tokenizer,
    )

    print("\nStarting training...\n")
    trainer.train()

    print("\nTraining complete!")
    print(f"Saving best model and tokenizer to {OUTPUT_DIR}")
    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print("\nAll done!")

if __name__ == "__main__":
    main()