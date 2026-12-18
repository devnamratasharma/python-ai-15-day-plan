
import asyncio
import time

texts = [
    "Python is a powerful programming language used for AI development.",
    "Async programming helps execute multiple tasks without blocking.",
    "Large language models can summarize long documents quickly.",
    "Semaphores control how many tasks run at the same time.",
    "RAG systems retrieve relevant information before generating answers."
]


async def summarise(sem, text):
    async with sem:
        await asyncio.sleep(1)
        return " ".join(text.split()[:5]) + "..."


async def main():
    sem = asyncio.Semaphore(2)

    results = await asyncio.gather(
        *[summarise(sem, text) for text in texts]
    )

    for i, summary in enumerate(results, start=1):
        print(f"{i}. {summary}")


if __name__ == "__main__":
    start = time.time()
    asyncio.run(main())
    print(f"Took {time.time() - start:.1f}s")
