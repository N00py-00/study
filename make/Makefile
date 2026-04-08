CXX = g++
CXXFLAGS = -Wall -Wextra -I../lib

TARGET = main

SRCS = $(wildcard ../src/*.cpp) $(wildcard ../lib/*.cpp)
OBJS = $(SRCS:.cpp=.o)

all: $(TARGET)

$(TARGET): $(OBJS)
	$(CXX) $(OBJS) -o $(TARGET)

%.o: %.cpp
	$(CXX) $(CXXFLAGS) -c $< -o $@

clean:
	rm -f $(OBJS) $(TARGET)

