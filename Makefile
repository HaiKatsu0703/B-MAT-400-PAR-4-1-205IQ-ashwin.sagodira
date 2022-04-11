##
## EPITECH PROJECT, 2022
## Epitech [WSL: Ubuntu-18.04]
## File description:
## Makefile
##

SRC	=	src//205IQ.py

OBJ	=	$(SRC)

NAME =	205IQ

all:
	cp --o $(OBJ) $(NAME)

clean:
	rm $(NAME)

fclean: clean

re: fclean all