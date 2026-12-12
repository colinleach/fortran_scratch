program annalyns_infiltration_test_main
  use TesterMain
  use annalyns_infiltration
  implicit none

  ! Task 1: Check if the fast attack option should be shown
  call assert_equal(.false., can_do_fast_attack(.true.), "1. fast attack: knight awake")
  call assert_equal(.true., can_do_fast_attack(.false.), "1. fast attack: knight asleep")

  ! Task 2: Check if the spy option should be shown
  call assert_equal(.false., can_spy(.false., .false., .false.), &
                   "2. spy: knight asleep, archer asleep, prisoner asleep")
  call assert_equal(.true., can_spy(.false., .false., .true.), &
                   "2. spy: knight asleep, archer asleep, prisoner awake")
  call assert_equal(.true., can_spy(.false., .true., .false.), &
                   "2. spy: knight asleep, archer awake, prisoner asleep")
  call assert_equal(.true., can_spy(.false., .true., .true.), &
                   "2. spy: knight asleep, archer awake, prisoner awake")
  call assert_equal(.true., can_spy(.true., .false., .false.), &
                   "2. spy: knight awake, archer asleep, prisoner asleep")
  call assert_equal(.true., can_spy(.true., .false., .true.), &
                   "2. spy: knight awake, archer asleep, prisoner awake")
  call assert_equal(.true., can_spy(.true., .true., .false.), &
                   "2. spy: knight awake, archer awake, prisoner asleep")
  call assert_equal(.true., can_spy(.true., .true., .true.), &
                   "2. spy: knight awake, archer awake, prisoner awake")

  ! Task 3: Check if the signal prisoner option should be shown
  call assert_equal(.false., can_signal_prisoner(.false., .false.), &
                   "3. signal: archer asleep, prisoner asleep")
  call assert_equal(.true., can_signal_prisoner(.false., .true.), &
                   "3. signal: archer asleep, prisoner awake")
  call assert_equal(.false., can_signal_prisoner(.true., .false.), &
                   "3. signal: archer awake, prisoner asleep")
  call assert_equal(.false., can_signal_prisoner(.true., .true.), &
                   "3. signal: archer awake, prisoner awake")

  ! Task 4: Check if the free prisoner option should be shown
  call assert_equal(.false., can_free_prisoner(.false., .false., .false., .false.), &
                   "4. free: knight asleep, archer asleep, prisoner asleep, no dog")
  call assert_equal(.true., can_free_prisoner(.false., .false., .false., .true.), &
                   "4. free: knight asleep, archer asleep, prisoner asleep, dog")
  call assert_equal(.true., can_free_prisoner(.false., .false., .true., .false.), &
                   "4. free: knight asleep, archer asleep, prisoner awake, no dog")
  call assert_equal(.true., can_free_prisoner(.false., .false., .true., .true.), &
                   "4. free: knight asleep, archer asleep, prisoner awake, dog")
  call assert_equal(.false., can_free_prisoner(.false., .true., .false., .false.), &
                   "4. free: knight asleep, archer awake, prisoner asleep, no dog")
  call assert_equal(.false., can_free_prisoner(.false., .true., .false., .true.), &
                   "4. free: knight asleep, archer awake, prisoner asleep, dog")
  call assert_equal(.false., can_free_prisoner(.false., .true., .true., .false.), &
                   "4. free: knight asleep, archer awake, prisoner awake, no dog")
  call assert_equal(.false., can_free_prisoner(.false., .true., .true., .true.), &
                   "4. free: knight asleep, archer awake, prisoner awake, dog")
  call assert_equal(.false., can_free_prisoner(.true., .false., .false., .false.), &
                   "4. free: knight awake, archer asleep, prisoner asleep, no dog")
  call assert_equal(.true., can_free_prisoner(.true., .false., .false., .true.), &
                   "4. free: knight awake, archer asleep, prisoner asleep, dog")
  call assert_equal(.false., can_free_prisoner(.true., .false., .true., .false.), &
                   "4. free: knight awake, archer asleep, prisoner awake, no dog")
  call assert_equal(.true., can_free_prisoner(.true., .false., .true., .true.), &
                   "4. free: knight awake, archer asleep, prisoner awake, dog")
  call assert_equal(.false., can_free_prisoner(.true., .true., .false., .false.), &
                   "4. free: knight awake, archer awake, prisoner asleep, no dog")
  call assert_equal(.false., can_free_prisoner(.true., .true., .false., .true.), &
                   "4. free: knight awake, archer awake, prisoner asleep, dog")
  call assert_equal(.false., can_free_prisoner(.true., .true., .true., .false.), &
                   "4. free: knight awake, archer awake, prisoner awake, no dog")
  call assert_equal(.false., can_free_prisoner(.true., .true., .true., .true.), &
                   "4. free: knight awake, archer awake, prisoner awake, dog")

  call test_report()

end program annalyns_infiltration_test_main
