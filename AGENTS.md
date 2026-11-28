# Repository Guidelines

## Project Structure & Module Organization

This project aims to track trading card prices on Cardmarket and measure the margin between the low and trend prices. The root `README.md` currently describes the project. When adding code, separate price retrieval, margin calculations, and output formatting so contributors can work on each independently. Document the source and test directories in the README once they exist.

## Architecture

The technology stack used will be Angular frontend + FastAPI python backend. The general workflow will be:

1. Request card prices from Angular page
2. The request from Angular makes an api request to an specific endpoint in the FastAPI backend
3. From FastAPI, the prices are download and stored locally as simple JSON files (for now).

## Project Structure

Project structure is as follows:

card-analyser/
├── AGENTS.md
├── README.md
├── .gitignore
├── src/
│   ├── frontend/       # Angular workspace
│   │   ├── angular.json
│   │   └── src/
│   └── backend/        # FastAPI app
│       └── app/
│           └── main.py
└── data/
    ├── mtg/
    └── riftbound/
    └── game/...

Src contains the related source code, divided into frontend and backend.
 Data only stores the fetched prices from Cardmarket and is refreshed daily but is ignored for github. It is divided into subdirectories containing prices for separate card games such as MTG and riftbound among others.

## Build, Test, and Development Commands

The repository has no build, test, or local run commands yet. Use `git status --short` to review pending changes and `git diff --check` to catch whitespace errors in tracked changes. When introducing a toolchain, add the prerequisite, setup, run, and test commands to the README and verify them from a fresh checkout.

## Coding Style & Naming Conventions

Choose indentation and formatting conventions with the implementation language and record them when adding the first source files. Use names that distinguish low price, trend price, and the computed margin. Document the margin formula and specify whether its result is a currency amount or a percentage.

## Testing Guidelines

There is no test framework or coverage threshold yet. When adding margin calculations, use fixed price inputs to test equal prices and both positive and negative differences. Add cases for missing prices and rounding once their expected behavior is defined. Keep unit tests independent of live Cardmarket responses and name each test for the behavior it verifies.

## Commit & Pull Request Guidelines

Git history contains only `Initial commit`, so there is no established commit format. Use short, descriptive subjects such as `Add margin calculation`. In pull requests, summarize the change, list the checks you ran, and link an issue when one exists. Include sample output when changing how prices or margins are displayed.

## Branching Strategy
Always create new branches when working on either a fix or a new feature
