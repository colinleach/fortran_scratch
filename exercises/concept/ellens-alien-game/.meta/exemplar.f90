module ellens_alien_game
  implicit none

  type :: alien
    integer, private :: x_coordinate
    integer, private :: y_coordinate
    integer, private :: health = 3
  contains
    procedure :: get_health
    procedure :: get_coordinates
    procedure :: hit
    procedure :: is_alive
    procedure :: teleport
    procedure :: collision_detection
  end type alien

contains

  ! Task 1
  function new_alien(x, y) result(created)
    integer, intent(in) :: x
    integer, intent(in) :: y
    type(alien) :: created

    created%x_coordinate = x
    created%y_coordinate = y
  end function new_alien

  integer function get_health(self)
    class(alien), intent(in) :: self

    get_health = self%health
  end function get_health

  function get_coordinates(self) result(coordinates)
    class(alien), intent(in) :: self
    integer :: coordinates(2)

    coordinates = [self%x_coordinate, self%y_coordinate]
  end function get_coordinates

  ! Task 2
  subroutine hit(self)
    class(alien), intent(inout) :: self

    self%health = max(self%health - 1, 0)
  end subroutine hit

  ! Task 3
  logical function is_alive(self)
    class(alien), intent(in) :: self

    is_alive = self%health > 0
  end function is_alive

  ! Task 4
  subroutine teleport(self, x_new, y_new)
    class(alien), intent(inout) :: self
    integer, intent(in) :: x_new
    integer, intent(in) :: y_new

    self%x_coordinate = x_new
    self%y_coordinate = y_new
  end subroutine teleport

  ! Task 5
  logical function collision_detection(self, other)
    class(alien), intent(in) :: self
    class(alien), intent(in) :: other

    collision_detection = self%x_coordinate == other%x_coordinate &
                          .and. self%y_coordinate == other%y_coordinate
  end function collision_detection

end module ellens_alien_game
