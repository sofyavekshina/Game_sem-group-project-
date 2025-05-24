import pyray as pr

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
TITLE_BAR_HEIGHT = 30

def main():
    pr.init_window(WINDOW_WIDTH, WINDOW_HEIGHT, "Custom Title Bar with Pyray")
    
    # Disable resizing using available flag
    pr.set_window_flags(pr.FLAG_WINDOW_UNRESIZABLE)
    
    # Remove default window decorations
    pr.set_window_style(pr.FLAG_WINDOW_UNDECORATED)

    # Define the title bar rectangle
    title_bar_rect = pr.Rectangle(0, 0, WINDOW_WIDTH, TITLE_BAR_HEIGHT)

    # Variables for dragging
    is_dragging = False
    last_mouse_position = pr.Vector2(0, 0)

    while not pr.window_should_close():
        pr.begin_drawing()
        pr.clear_background(pr.Color(30, 30, 30, 255))

        mouse_point = pr.get_mouse_position()

        # Handle dragging
        if pr.is_mouse_button_pressed(pr.MOUSE_LEFT_BUTTON):
            if pr.check_collision_point_rec(mouse_point, title_bar_rect):
                is_dragging = True
                last_mouse_position = mouse_point

        if pr.is_mouse_button_released(pr.MOUSE_LEFT_BUTTON):
            is_dragging = False

        if is_dragging:
            delta = pr.vector2_subtract(mouse_point, last_mouse_position)
            new_pos = pr.vector2_add(pr.Vector2(pr.get_window_position().x, pr.get_window_position().y), delta)
            pr.set_window_position(int(new_pos.x), int(new_pos.y))
            last_mouse_position = mouse_point

        # Draw custom title bar
        pr.draw_rectangle_rec(title_bar_rect, pr.Color(75, 75, 75, 255))
        pr.draw_text("My Custom Title", 10, 5, 20, pr.Color(240, 240, 240, 255))

        # Optional: Close button
        close_button_rect = pr.Rectangle(WINDOW_WIDTH - 40, 5, 30, 20)
        pr.draw_rectangle_rec(close_button_rect, pr.Color(200, 50, 50, 255))
        pr.draw_text("X", WINDOW_WIDTH - 34, 7, 16, pr.WHITE)

        if pr.check_collision_point_rec(mouse_point, close_button_rect) and pr.is_mouse_button_pressed(pr.MOUSE_LEFT_BUTTON):
            break

        pr.end_drawing()

    pr.close_window()

if __name__ == "__main__":
    main()