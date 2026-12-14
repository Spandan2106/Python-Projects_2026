PADDLE_WIDTH = 15
PADDLE_HEIGHT = 100
            right_score += 1
            start_countdown()
        # Ball goes outside right side
        elif ball.left > WIDTH:
            left_score += 1
            start_countdown()
        # Check winner
        if left_score >= WINNING_SCORE or right_score >= WINNING_SCORE:
            game_state = "game_over"
    # Draw everything
    draw_game()
    # Control FPS
    clock.tick(60)
pygame.quit()
