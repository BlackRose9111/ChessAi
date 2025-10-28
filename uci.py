import sys

import chess
from main import ChessAi, BetterChessAi

print("id name RoseAI")
sys.stdout.flush()
print("id author BlackRose")
sys.stdout.flush()
#ai = ChessAi(uci=True)
ai = BetterChessAi(uci=True)
while True:
    command = sys.stdin.readline()
    if not command:
        break
    command = command.strip()
    match command:
        case "uci":
            print("uciok")
            sys.stdout.flush()
        case "isready":
            print("readyok")
            sys.stdout.flush()
        case "ucinewgame":
            ai.board.reset()
        case cmd if cmd.startswith("position"):
            parts = cmd.split()
            if "startpos" in parts:
                ai = ChessAi(uci=True)
                moves_index = parts.index("moves") if "moves" in parts else len(parts)
                for move_uci in parts[moves_index + 1:]:
                    move = chess.Move.from_uci(move_uci)
                    ai.board.push(move)
            elif "fen" in parts:
                fen_index = parts.index("fen") + 1
                fen_parts = []
                for part in parts[fen_index:]:
                    if part == "moves":
                        break
                    fen_parts.append(part)
                fen = ' '.join(fen_parts)
                ai = BetterChessAi(uci=True, board=chess.Board(fen))

                moves_index = parts.index("moves") if "moves" in parts else len(parts)
                for move_uci in parts[moves_index + 1:]:
                    move = chess.Move.from_uci(move_uci)
                    ai.board.push(move)
        case _cmd if _cmd.startswith("go"):
            best_move = ai.make_move()
            if best_move is not None:
                print(f"bestmove {best_move}")
                sys.stdout.flush()
            else:
                print("bestmove (none)")
                sys.stdout.flush()
        case "quit":
            break


