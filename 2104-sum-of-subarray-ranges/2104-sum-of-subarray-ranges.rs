
impl Solution {
    pub fn sub_array_ranges(nums: Vec<i32>) -> i64 {
        Self::sum_subarray_max(&nums) - Self::sum_subarray_min(&nums)
    }

    fn sum_subarray_min(nums: &[i32]) -> i64 {
        let n = nums.len();
        let mut stack: Vec<usize> = Vec::new();
        let mut sum: i64 = 0;

        for i in 0..=n {
            while let Some(&mid) = stack.last() {
                if i < n && nums[mid] < nums[i] {
                    break;
                }

                stack.pop();

                let left = stack.last().map_or(-1, |&x| x as isize);
                let right = i as isize;

                sum += nums[mid] as i64
                    * (mid as isize - left) as i64
                    * (right - mid as isize) as i64;
            }

            if i < n {
                stack.push(i);
            }
        }

        sum
    }

    fn sum_subarray_max(nums: &[i32]) -> i64 {
        let n = nums.len();
        let mut stack: Vec<usize> = Vec::new();
        let mut sum: i64 = 0;

        for i in 0..=n {
            while let Some(&mid) = stack.last() {
                if i < n && nums[mid] > nums[i] {
                    break;
                }

                stack.pop();

                let left = stack.last().map_or(-1, |&x| x as isize);
                let right = i as isize;

                sum += nums[mid] as i64
                    * (mid as isize - left) as i64
                    * (right - mid as isize) as i64;
            }

            if i < n {
                stack.push(i);
            }
        }

        sum
    }
}
