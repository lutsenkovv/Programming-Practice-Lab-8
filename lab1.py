from typing import List, Optional, Annotated

import typer

app = typer.Typer()


@app.command()
def main(
    numbers: Annotated[Optional[List[int]], typer.Argument()] = None,
    file: Annotated[Optional[str], typer.Option("-f")] = None,
    output: Annotated[Optional[str], typer.Option("-o")] = None):
    if numbers:
        sum_number = sum(numbers)
        print(sum_number)
    elif file:
        numbers = []
        with open(file, "r") as f:
            for line in f:
                try:   
                    numbers.append(int(line.strip()))
                except ValueError:
                    print("")
                sum_number = sum(numbers)
        if output:
            with open(output, "w") as w:
                w.write(str(sum_number))
        else:
            print(sum_number)
            

if __name__ == "__main__":
    app()

