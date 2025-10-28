import chess
import random

class ChessAi:

    piece_values = {
        chess.PAWN: 1,
        chess.KNIGHT: 3,
        chess.BISHOP: 3,
        chess.ROOK: 5,
        chess.QUEEN: 9,
        chess.KING: 0
    }

    central_squares = [
        chess.D4, chess.D5, chess.E4, chess.E5,
        chess.C3, chess.C4, chess.C5, chess.C6,
        chess.F3, chess.F4, chess.F5, chess.F6
    ]

    def __init__(self, board: chess.Board = None, uci: bool = False):
        self.board = board if board else chess.Board()
        self.UCI = uci



    def is_white(self) -> bool:
        return self.board.turn if self.board else True
    def make_move(self) -> chess.Move | None:
        if self.board.is_game_over():
            return None

        legal_moves = list(self.board.legal_moves)
        best_score = -float('inf')
        best_moves = []

        for _move in legal_moves:
            score = self.minimax_2ply(_move)
            if score > best_score:
                best_score = score
                best_moves = [_move]
            elif score == best_score:
                best_moves.append(_move)

        best_move = random.choice(best_moves)
        self.board.push(best_move)
        return best_move if not self.UCI else best_move.uci()

    def board_fen(self) -> str:
        print(self.board.fen())
        return self.board.fen()

    def print_board(self):
        print(self.board)

    def eval(self, _move):
        self.board.push(_move)
        score = 0
        for square in chess.SQUARES:
            piece = self.board.piece_at(square)
            if piece:
                value = self.piece_values[piece.piece_type]
                if piece.color == self.is_white():
                    score += value
                else:
                    score -= value
        # simple positional heuristics: central control
        for square in self.central_squares:
            piece = self.board.piece_at(square)
            if piece:
                if piece.color == self.is_white:
                    score += 0.3
                else:
                    score -= 0.3
        self.board.pop()
        return score

    def minimax_2ply(self, _move):
        """Greedy 2-ply lookahead: AI move, then opponent's best reply"""
        self.board.push(_move)
        opponent_best_score = -float('inf')
        for reply in self.board.legal_moves:
            reply_score = self.eval(reply)  # 1-ply evaluation for opponent
            if reply_score > opponent_best_score:
                opponent_best_score = reply_score
        self.board.pop()
        return -opponent_best_score  # assume opponent tries to minimize AI's score




class BetterChessAi(ChessAi):
    def minimax_2ply(self, _move):
        """Improved 2-ply lookahead with basic capture consideration"""
        self.board.push(_move)
        opponent_best_score = -float('inf')
        for reply in self.board.legal_moves:
            reply_score = self.eval(reply)
            # Prioritize captures
            if self.board.is_capture(reply):
                captured_piece = self.board.piece_at(reply.to_square)
                if captured_piece:
                    reply_score += self.piece_values[captured_piece.piece_type] * 0.5
            if reply_score > opponent_best_score:
                opponent_best_score = reply_score
        self.board.pop()
        return -opponent_best_score