import pygame

pygame.init()

font=pygame.font.Font(None, 50)

# Create the window
width = 800
height = 600

# Speeds
paddle_speed=10
ball_x_speed=7
ball_y_speed=0

# Scored
Player1_score=0
Player2_score=0

screen = pygame.display.set_mode((width, height))

# Colours
black = (0, 0, 0)
white = (255, 255, 255)
background_color=(20,20,20)

# Paddles and ball
paddle1 = pygame.Rect(50, 250, 15, 100)
paddle2 = pygame.Rect(750, 250, 15, 100)
ball=pygame.Rect(400,300,15,15)

clock=pygame.time.Clock()


# Game loop
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys=pygame.key.get_pressed()
    
    screen.fill(background_color)
    score1_text=font.render(str(Player1_score),True, white)
    score2_text=font.render(str(Player2_score),True, white)
    screen.blit(score1_text, (350,20))
    screen.blit(score2_text, (480,20))

    if Player1_score >= 3:
        ball_x_speed=0
        ball_y_speed=0
        winner_text1=font.render("Winner is player 1, Press R to restart!",True, white)
        screen.blit(winner_text1, (100,200))
        if keys[pygame.K_r]:
            Player1_score=0
            Player2_score=0
            ball_x_speed=7
            ball_y_speed=5 

    if Player2_score >= 3:
        ball_x_speed=0
        ball_y_speed=0
        winner_text2=font.render("Winner is player 2, Press R to restart!",True, white)
        screen.blit(winner_text2, (100,200))
        if keys[pygame.K_r]:
            Player1_score=0
            Player2_score=0
            ball_x_speed=7
            ball_y_speed=0            
        

    pygame.draw.rect(screen, white, paddle1)
    pygame.draw.rect(screen, white, paddle2)
    pygame.draw.rect(screen, white, ball)
    
    pygame.display.flip()

    #ball movement:
    ball.x += ball_x_speed
    ball.y -= ball_y_speed

    if ball.right > width:
        Player1_score+=1
        ball.x=400
        ball.y=300
        ball_x_speed=-ball_x_speed
        ball_y_speed=0 
         
    if ball.left < 0:
        Player2_score+=1
        ball.x=400
        ball.y=300
        ball_x_speed=-ball_x_speed
        ball_y_speed=0 

    if ball.bottom > height or ball.top < 0:
         ball_y_speed =-ball_y_speed

    if ball.colliderect(paddle1) and ball_x_speed <0: 
        offset1=ball.centery-paddle1.centery
        ball_x_speed=-ball_x_speed
        normalized_offset1=offset1 / (paddle1.height/2)
        ball_y_speed=-5*normalized_offset1

    if ball.colliderect(paddle2) and ball_x_speed >0:
        ball_x_speed=-ball_x_speed
        offset2=ball.centery-paddle2.centery
        normalized_offset2=offset2 / (paddle2.height/2)
        ball_y_speed=-5*normalized_offset2

    

    #Paddle1
    if keys[pygame.K_w]:
        paddle1.y -= paddle_speed
    if keys[pygame.K_s]:
            paddle1.y += paddle_speed 
    #Paddle2
    if keys[pygame.K_UP]:
            paddle2.y -= paddle_speed
    if keys[pygame.K_DOWN]:
            paddle2.y += paddle_speed 

    #Paddle movement limits
    paddle1.clamp_ip(screen.get_rect())
    paddle2.clamp_ip(screen.get_rect())    

    clock.tick(60)

pygame.quit()
