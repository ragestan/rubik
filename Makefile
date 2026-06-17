NAME = rubik

all: $(NAME)

$(NAME): solver.py cube.py
	cp solver.py $(NAME)
	chmod +x $(NAME)

clean:
	rm -f $(NAME) *.pkl

fclean: clean
	rm -f *.pyc __pycache__/*

re: fclean all

.PHONY: all clean fclean re